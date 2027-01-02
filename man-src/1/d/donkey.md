---
title: "donkey(1)"
name: "donkey"
section: "1"
letter: "d"
url: "/docs/linux/man/1-donkey/"
description: "donkey – alternative for S/KEY's \"key\" command."
---

<p>donkey – alternative for S/KEY's &quot;key&quot; command.</p> <h2>SYNOPSIS</h2>
<p>donkey [options] sequence seed donkey -i</p><p>key [option] sequence seed key -i</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>donkey</b>, and <b>key</b> commands. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in /usr/share/doc/donkey</p>
<p><b>donkey</b> is an alternative for S/KEY's &quot;key&quot; command. The new feature that the original key doesn't have is print an entry for skeykeys as follows;</p>
 <pre>kazu 0099 al02004          115d83956f1089b6  Apr 26,1995 22:13:27</pre> 
<p>This means that donkey is also an alternative for &quot;keyinit&quot;. Since the entry is printed to stdout (not to /etc/skeykeys), you can easily sent it to a remote operator by e-mail (with a PGP signature or something). So it is possible to initiate S/KEY without loginging onto the console of the host.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-n</b></dt> 
<dd><i>num</i> specify the number of keys to be calculated.</dd> 
<dt><b>-f</b></dt> 
<dd><i>func</i> choose a hash function - one of <b>MD4</b> or <b>MD5</b>  </dd>
</dl> <h2>EXAMPLES</h2> <h3>(1) Calculate an One-Time-Password.</h3>
<p>Execute Donkey with a sequence number and a seed, then input your passphrase.</p>
 <pre>% donkey 80 is12345
Enter passphrase : xxxxxxxxxxxxxxxxxxxxxxx
SOFT O SAW SWAB CON RODE</pre> 
<p>You can choose the hash function.</p>
 <pre>% donkey 80 is12345
Enter passphrase : xxxxxxxxxxxxxxxxxxxxxxx
SOFT O SAW SWAB CON RODE
%donkey -f md5 80 is12345
Enter passphrase : xxxxxxxxxxxxxxxxxxxxxxx
LACK WIN ROSE ANNA STUN REEK</pre> 
<p>The default hash function is MD4 due to historical reasons.</p>
 <h3>(2) Calculate several One-Time-Passwords at once.</h3>
<p>Use the -n option.</p>
 <pre>% donkey -n 10 80 is12345
Enter passphrase : xxxxxxxxxxxxxxxxxxxxxxx
71: WORE HELL CUB FAR DORA MALE  
72: SAIL DAN DONE BEER DAYS MOS  
73: PAN TONE THAT TOUT BURY EST  
74: KEN ROAM HEAT NAN MEAN HEN   
75: MINI MARS HASH BOTH SITU SING
76: TOW SHIN FLUE ARID AHOY NE   
77: SLID LEEK NO TREE STOW BEY   
78: RUDY WINE GIFT FUSS AGEE SUE 
79: GELD THIN MAID THIN BUD TURF 
80: SOFT O SAW SWAB CON RODE     </pre> 
<p>Note that though &quot;Enter passphrase&quot; is printed out to the standard error stream, the One-Time-Passwords are written to the standard output stream, so you can redirect the output safely.</p>
 <h3>(3) Print an skeykeys entry.</h3>
<p>Use the -i option without arguments. Then, enter the login name, the sequence number and the seed. Input your passphrase twice to get the entry.</p>
 <pre>% donkey -i
Enter login name [default kazu]: 
Enter sequence 1 to 999 [default 99]: 
Enter new seed [default ur18122]: 
Please choose passphrase between 8 and 256 characters.
Enter passphrase : xxxxxxxxxxxxxxxxxxxxxxxxxxx
Re-enter passphrase : xxxxxxxxxxxxxxxxxxxxxxxxxxx
kazu 0099 ur18122          fc5b023e684968ff  Oct 02,1995 16:15:30
WINK SEAM GRAB ROAD HELL FEST</pre> 
 <h2>BUGS</h2>
<p>Things to do:</p>
<dl> 
<dt>Support other one time passwords such as OTP.</dt> 
 
<dt>Support other secure hash functions.</dt> 

</dl> <h2>AUTHOR</h2>
<p>This program is developed by Kazuhiko Yamamoto &lt;kazu@is.aist-nara.ac.jp&gt;. This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, based on the documentation of this program, for the Debian GNU/Linux system (but may be used by others).</p>
