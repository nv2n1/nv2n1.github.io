---
title: "pam_systemd_loadkey(8)"
name: "pam_systemd_loadkey"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_systemd_loadkey/"
description: "pam_systemd_loadkey – Read password from kernel keyring and set it as PAM authtok"
---

<p>pam_systemd_loadkey – Read password from kernel keyring and set it as PAM authtok</p> <h2>SYNOPSIS</h2>
<pre><code>pam_systemd_loadkey.so</code></pre><h2>DESCRIPTION</h2>
<p><b>pam_systemd_loadkey</b> reads a NUL-separated password list from the kernel keyring, and sets the last password in the list as the PAM authtok, which can be used by e.g. <b><a href="/docs/linux/man/3-pam_get_authtok/">pam_get_authtok</a></b>(3).</p>
<p>The password list is supposed to be stored in the &quot;user&quot; keyring of the root user, by an earlier call to <b><a href="/docs/linux/man/1-systemd-ask-password/">systemd-ask-password</a></b>(1) with <b>--keyname=</b>. You can pass the keyname to <b>pam_systemd_loadkey</b> via the <b>keyname=</b> option.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><i>keyname=</i></p>
<p>Takes a string argument which sets the keyname to read. The default is &quot;cryptsetup&quot;. During boot, <b>systemd-cryptsetup@.service</b>(8) stores a passphrase or PIN in the keyring. The LUKS2 volume key can also be used, via the <b>link-volume-key</b> option in <b><a href="/docs/linux/man/5-crypttab/">crypttab</a></b>(5).</p><p><b>Table 1.  Possible values for <i>keyname</i>.</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Value</b></td> <td><b>Description</b></td> </tr> <tr> <td>cryptsetup</td> <td>Passphrase or recovery key</td> </tr> <tr> <td>fido2-pin</td> <td>Security token PIN</td> </tr> <tr> <td>luks2-pin</td> <td>LUKS2 token PIN</td> </tr> <tr> <td>tpm2-pin</td> <td>TPM2 PIN</td> </tr>
</table>
<p>Added in version 255. <br/>
</p> <p><i>debug</i></p>
<p>The module will log debugging information as it operates.</p><p>Added in version 255.</p> <h2>EXAMPLE</h2>
<p>This module is intended to be used when you use LUKS with a passphrase, enable autologin in the display manager, and want to unlock Gnome Keyring / KDE KWallet automatically. So in total, you only enter one password during boot.</p>
<p>You need to set the password of your Gnome Keyring/KWallet to the same as your LUKS passphrase. Then add the following lines to your display manager's PAM config under /etc/pam.d/ (e.g. sddm-autologin):</p>
 <pre>-auth       optional    pam_systemd_loadkey.so
-auth       optional    pam_gnome_keyring.so
-session    optional    pam_gnome_keyring.so auto_start
-session    optional    pam_kwallet5.so auto_start</pre> <p>And add the following lines to your display manager's systemd service file, so it can access root's keyring:</p>
 <pre>[Service]
KeyringMode=inherit</pre> <p>In this setup, early during the boot process, <b>systemd-cryptsetup@.service</b>(8) will ask for the passphrase and store it in the kernel keyring with the keyname &quot;cryptsetup&quot;. Then when the display manager does the autologin, <b>pam_systemd_loadkey</b> will read the passphrase from the kernel keyring, set it as the PAM authtok, and then <b>pam_gnome_keyring</b> and <b>pam_kwallet5</b> will unlock with the same passphrase.</p>
