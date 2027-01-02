---
title: "encryptTotpSecrets(1)"
name: "encrypttotpsecrets"
section: "1"
letter: "e"
url: "/docs/linux/man/1-encrypttotpsecrets/"
description: "encryptTotpSecret – A tool to encrypt existing TOTP secrets"
---

<p>encryptTotpSecret – A tool to encrypt existing TOTP secrets</p> <h2>SYNOPSIS</h2>
<pre><code>  encryptTotpSecret [options]</code></pre><h2>DESCRIPTION</h2>
<p>This script is a migration tool that you can use after enabling TOTP secret encryption in the Manager. It will make sure that existing secrets are encrypted, and not just newly registered secrets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print a brief help message and exit.</dd> 
<dt><b>--dry-run</b>, <b>-n</b></dt> 
<dd>Prevent the script from saving modifications to the session database</dd> 
<dt><b>--update</b>, <b>-u</b></dt> 
<dd>By default, secrets that are already in encrypted form are skipped by the script. Use this option to force already encrypted secrets to be decrypted, then re-encrypted using a different key (or decrypted)</dd> 
<dt><b>--old-key</b>, <b>-o</b></dt> 
<dd>The key used to decrypt secrets in <b>--update</b> mode. <p>By default, the <b>totp2fKey</b> or <b>key</b> LemonLDAP::NG configuration parameters are used.</p> </dd> 
<dt><b>--new-key</b>, <b>-k</b></dt> 
<dd>The key used to encrypt secrets. Use <b>-u -k DECRYPT</b> to decrypt secrets instead. <p>By default, the <b>totp2fKey</b> or <b>key</b> LemonLDAP::NG configuration parameters are used.</p> </dd> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Encrypt existing TOTP secrets even if encryption is disabled in the configuration</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Increase the level of details provided by the script</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Maxime Besson, &lt;maxime.besson@worteks.com&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright (C) 2008-2016 by Xavier Guimard, &lt;x.guimard@free.fr&gt;</dt> 
 
<dt>Copyright (C) 2008-2016 by Clément Oudot, &lt;clem.oudot@gmail.com&gt;</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
