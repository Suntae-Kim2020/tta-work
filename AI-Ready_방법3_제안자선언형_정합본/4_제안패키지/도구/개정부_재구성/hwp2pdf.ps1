param([string]$src, [string]$out, [string]$log)
"start" | Out-File $log -Encoding utf8
$h = New-Object -ComObject HWPFrame.HwpObject
"created" | Out-File $log -Append -Encoding utf8
$r = $h.Open($src, "HWPX", "forceopen:true")
"open=$r pages=$($h.PageCount)" | Out-File $log -Append -Encoding utf8
$s = $h.SaveAs($out, "PDF", "")
"save=$s" | Out-File $log -Append -Encoding utf8
$h.Clear(1)
$h.Quit()
"done" | Out-File $log -Append -Encoding utf8
