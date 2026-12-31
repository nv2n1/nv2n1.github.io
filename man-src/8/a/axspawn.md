---
title: "axspawn(8)"
name: "axspawn"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axspawn/"
description: "axspawn – Allow automatic login to a Linux system."
---

<p>axspawn – Allow automatic login to a Linux system.</p> <h2>SYNOPSIS</h2>
<pre><code>axspawn [--pwprompt PR0MPT, -p PR0MPT] [--changeuser, -c] [--rootlogin, -r] [--only-md5] [--wait, -w]</code></pre><h2>DESCRIPTION</h2>
<p><b>Axspawn</b> will check if the peer is an AX.25 connect, the callsign a valid Amateur Radio callsign, strip the SSID, check if UID/GID are valid, allow a password-less login if the password-entry in /etc/passwd is “+” or empty; in every other case login will prompt for a password.</p>
<p><b>Axspawn</b> can create user accounts automatically. You may specify the user shell, first and maximum user id, group ID in the config file and (unlike WAMPES) create a file “/etc/ax25/ax25.profile” which will be copied to ~/.profile.</p> <h2>SECURITY</h2>
<p>Auto accounting is a security problem by definition. Unlike WAMPES, which creates an empty password field, Axspawn adds an “impossible” ('+') password to /etc/passwd. Login gets called with the “-f” option, thus new users have the chance to login without a password. (I guess this won't work with the shadow password system).</p>
<p>Of course <b>axspawn</b> does callsign checking: Only letters and numbers are allowed, the callsign must be longer than 4 characters and shorter than 6 characters (without SSID). There must be at least one digit, and max. two digits within the call. The SSID must be within the range of 0 and 15. Please drop me a note if you know a valid Amateur Radio callsign that does not fit this pattern _and_ can be represented correctly in AX.25.</p>
<p>axspawn also has the well known authentication mechanisms of the AX.25 bbs <b>baycom (sys)</b> and <b>md5</b> standards. axspawn searches in /etc/ax25/bcpasswd (first) and ~user/.bcpasswd (second) for a match of the required authentication mechanism and password. md5 and baycom passwords may differ. md5 passwords gain over baycom passwords.</p>
<p>Note: you could &quot;lock&quot; special &quot;friends&quot; out by specifying an empty password in /etc/ax25/bcpasswd (line &quot;n0call:md5:&quot;). -&gt; md5 Passwords are enforced. But the length is shorter than the minimum (len 8 for md5, len 20 for baycom); user's password file is not searched because in /etc/ax25/bcpasswd its already found..</p>
<p>Syntax and caveeats for /etc/ax25/bcpasswd: <br/> - Has to be a regular file (no symlink). Not world-readable/writable. <br/> - Example lines: <br/> # Thomas <br/> dl9sau:md5:abcdefgh <br/> # Test <br/> te1st:sys:12345678901234567890 <br/> # root <br/> root:md5:ziz7AoxuAt6jeuthTheexet0uDa9iefuAeph3eelAetahmi0 <br/> # misconfiguration: <br/> thisbadlineisignored <br/> # With this line <br/> systempasswordonly <br/> # .. axspan will not look in user's homedir for his .bcpasswd</p>
<p>Syntax and caveeats for user's .bcpasswd in his $HOME: <br/> - Has to be a regular file (no symlink). Neither group- nor world- <br/> read-/writable. Has to be owned by the user or uid 0 (root). <br/> - Example lines: <br/> # could be shorter <br/> md5:abcdefgh <br/> # should be longer <br/> sys:12345678901234567890</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p DB0FHN or --pwprompt DB0FHN</b></dt> 
<dd>While baycom or md5 password authentication (see above), the password prompt is set to the first argument (DB0FHN in this example). This may be needed for some packet-radio terminal programs for detecting the password prompt properly.</dd> 
<dt><b>-c, --changeuser</b></dt> 
<dd>Allow connecting ax25 users to change their username for login. They'll be asked for their real login name.</dd> 
<dt><b>-e, --embedded</b></dt> 
<dd>Special treatment for axspawn on non-standard conform embedded devices. I.e. openwrt has no true /bin/login: if you use it as a real login program, it raises a security hole.</dd> 
<dt><b>-r, --rootlogin</b></dt> 
<dd>Permit login as user root. Cave: only md5 or baycom style is allowed; no plaintext password.</dd> 
<dt><b>--only-md5</b></dt> 
<dd>Insist in md5 authentication during login. If no password for the user is found, or it is not md5, then no other login mechanism is granted. This option, in combination with -c and -r, may be a useful configuration for systems where no ax25 user accounts are available, but you as sysop would like to have a login access for your administrative tasks.</dd> 
<dt><b>-w, --wait</b></dt> 
<dd>Eats the first line the user sends. This feature is useful if you have TCP VC connects to the same Call+SSID. It is now obsolete, because ax25d is the right place for this and implements this functionality better.</dd> 
<dt>Theses are options and not part of the preferences because you _may_ like to have on every interface definition in ax25d.conf (where axspawn is started from) a different behaviour.</dt> 

</dl> <h2>FILES</h2>
<pre>/etc/passwd
/etc/ax25/ax25.profile
/etc/ax25/axspawn.conf</pre>
<p>/etc/ax25/bcpasswd <br/> ~/.bcpasswd <br/>
</p> <h2>SEE ALSO</h2>
<p><b>axspawn.conf</b>(5), <b><a href="/docs/linux/man/8-ax25d/">ax25d</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Joerg Reuter DL1BKE &lt;jreuter@poboxes.com&gt;</p>
