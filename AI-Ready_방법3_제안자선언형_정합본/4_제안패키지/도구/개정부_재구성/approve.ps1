# 한글 COM이 띄운 '파일 접근 허용' 창 가운데, 메시지에 대상 경로가 들어 있는 것만 '모두 허용'으로 누른다.
# 다른 파일·다른 종류의 창은 건드리지 않고 그 내용을 출력한다.
param([string]$target)
Add-Type -AssemblyName UIAutomationClient, UIAutomationTypes
Add-Type @"
using System; using System.Runtime.InteropServices; using System.Collections.Generic;
public class HwpWin { public delegate bool P(IntPtr h, IntPtr l);
 [DllImport("user32.dll")] public static extern bool EnumWindows(P f, IntPtr l);
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
 [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint m, IntPtr w, IntPtr l);
 public static List<IntPtr> L(uint pid){ var r=new List<IntPtr>(); EnumWindows((h,l)=>{uint p; GetWindowThreadProcessId(h,out p); if(p==pid) r.Add(h); return true;}, IntPtr.Zero); return r; } }
"@
$AE = [System.Windows.Automation.AutomationElement]
foreach ($p in Get-Process Hwp -ErrorAction SilentlyContinue) {
  foreach ($h in [HwpWin]::L([uint32]$p.Id)) {
    try { $e = $AE::FromHandle($h) } catch { continue }
    $btn = $e.FindFirst([System.Windows.Automation.TreeScope]::Descendants, (New-Object System.Windows.Automation.PropertyCondition($AE::NameProperty, "모두 허용 : ALT+N")))
    if (-not $btn) { continue }
    $m = $e.FindFirst([System.Windows.Automation.TreeScope]::Descendants, (New-Object System.Windows.Automation.PropertyCondition($AE::AutomationIdProperty, "PART_Message")))
    $msg = if ($m) { $m.Current.Name } else { "" }
    if ($msg.StartsWith($target)) {
      $btn.SetFocus()
      [HwpWin]::PostMessage($h, 0x100, [IntPtr]0x20, [IntPtr]1) | Out-Null
      Start-Sleep -Milliseconds 200
      [HwpWin]::PostMessage($h, 0x101, [IntPtr]0x20, [IntPtr]0xC0000001) | Out-Null
      "allowed"
    } else { "OTHER: $msg" }
  }
}
