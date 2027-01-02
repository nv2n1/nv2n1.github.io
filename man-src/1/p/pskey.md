---
title: "pskey(1)"
name: "pskey"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pskey/"
description: "pskey – Print prescaler key"
---

<p>pskey – Print prescaler key</p>
 <h2>SYNOPSIS</h2>
<pre><code>pskey [options] file [file] [...] [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Read the prescaler section of a <b>.pib</b> file and print the SHA256 digest (key) on stdout. The digest acts as a finger-print of the prescalers stored within and may be used to compare prescalers and detect changes. Only the prescaler section is read. The rest of the PIB is ignored.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>q</b></dt> 
<dd>Enable quiet mode. This suppresses the filename after prescaler keys on output.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. This option has no effect at present. None.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of an Atheros Parameter Information Block (<b>PIB</b>) file. This file is not modified. By convention, PIB files have a <b>.pib</b> extenstion but this program does not enforce that convention but invalid PIB files will be rejected on input.  </dd>
</dl> <h2>DISCLAIMER</h2>
<p>PIB file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify PIB file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>This example prints the SHA256 digest for the prescaler section in file <b>v3.3.4.pib</b>. The digest uniquely identifies that particular prescaler set. PIB files with the same prescaler digest contain the same prescaler set.</p>

<p> <br/> # pskey v3.3.4.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.4.pib</p>

<p>The next example is the same as before but does not print the input filename after the key.</p>

<p> <br/> # pskey v3.3.4.pib -q <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4</p>

<p>The next example does the same for all <b>.pib</b> files in the current folder. Observe that several files have the same fingerprint and so contain identical prescaler sets. Prescalers are designed to satisfy EMI requirements for various applications and world regions. It is critical that the correct prescalers are used.</p>

<p> <br/> # pskey *.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 2008-06-25.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v2.0.4.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.0.1.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.0.4.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.0.5.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.1.0.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.1.3.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.1.4.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.1.6.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.1.7.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.1.8.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.1.9.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.2.0.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.0.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.1.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.2.pib <br/> 980444623A8B8E76121E5014B054D9D1306C06C4D7FD7E2E158D13C9B24CFDE1 v3.3.4-1.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.4-2.pib <br/> 649C3B280E20A78994D11048C6E2ABEB6BA5DBCBBE3BA2BDD3BA3C3CFF8EF7E4 v3.3.4-RC9.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.4.pib</p>

<p>The next example does the same as the previous one but sorts on the digest in order to group files by their prescaler sets. This highlights the fact that we have four different prescaler sets in the group and two files are apparently different from the others. The <b>sort</b> program is a Linux utility and may not be available on some systems.</p>

<p> <br/> # pskey *.pib | sort <br/> 649C3B280E20A78994D11048C6E2ABEB6BA5DBCBBE3BA2BDD3BA3C3CFF8EF7E4 v3.3.4-RC9.pib <br/> 980444623A8B8E76121E5014B054D9D1306C06C4D7FD7E2E158D13C9B24CFDE1 v3.3.4-1.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.0.4.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.1.0.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.1.3.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.1.4.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.1.7.pib <br/> 9D6F711B81BEAE3DE9182ECC264C47DDD187264A2B89A162C54F3C1FDD5CE240 v3.2.0.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 2008-06-25.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v2.0.4.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.0.1.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.0.5.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.1.6.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.1.8.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.1.9.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.0.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.1.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.2.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.4-2.pib <br/> AF26B02BB5044BE70986A5C2F5705671213D63A7827928C240D131E940EF4FC4 v3.3.4.pib</p>
 <h2>DISCLAIMER</h2>
<p>PIB file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify PIB file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>psgraph</b>(<b>7),</b> <b>psin</b>(<b>1</b>), <b>psout</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
