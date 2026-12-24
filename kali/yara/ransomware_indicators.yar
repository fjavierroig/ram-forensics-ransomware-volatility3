// Generic ransomware indicators for strings/YARA triage of memory images.
// Triage only: a hit is a lead to verify in Volatility output, not a finding.
rule Ransomware_Note_Strings {
    strings:
        $a = "your files have been encrypted" nocase wide ascii
        $b = "decrypt your files" nocase wide ascii
        $c = "pay" nocase wide ascii
        $d = ".onion" nocase wide ascii
        $e = "bitcoin" nocase wide ascii
    condition:
        2 of them
}
rule Ransomware_ShadowCopy_Deletion {
    strings:
        $a = "vssadmin delete shadows" nocase wide ascii
        $b = "bcdedit" nocase wide ascii
        $c = "wbadmin delete catalog" nocase wide ascii
    condition:
        any of them
}
