---

title: "fprintd-delete(1)"
name: "fprintd-delete"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fprintd-delete/"
description: "fprintd – Fingerprint management daemon, and test applications"
---

<p>fprintd – Fingerprint management daemon, and test applications</p> <h2>SYNOPSIS</h2>
<p>fprintd-enroll [-f finger] [usename]</p><p>fprintd-list username [usernames...]</p><p>fprintd-verify [-f finger] [usename]</p><p>fprintd-delete username [usernames...]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>fprintd</b> command-line utilities.</p>
<p>The <b>fprintd</b> daemon is accessed through <b>D-Bus</b> by those command-line utilities.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>username</b></dt> 
<dd>The username for the user for which you want to query or modify the fingerprint database. <p>Note that <b>fprintd-list</b> and <b>fprintd-delete</b> require at least one username to be passed, and support multiple usernames.</p> <p><b>fprintd-enroll</b> and <b>fprintd-verify</b> will use the current username if none are passed on the command-line.</p> </dd> 
<dt><b>-f finger</b></dt> 
<dd>For <b>fprintd-enroll</b>, the finger to enroll. Possible values are: <p>left-thumb, left-index-finger, left-middle-finger, left-ring-finger, left-little-finger, right-thumb, right-index-finger, right-middle-finger, right-ring-finger, right-little-finger.</p> <p>The default is to choose automatically, selecting the first available finger for swipe devices, or all the enrolled fingers, for press devices.</p> </dd>
</dl> <h2>TEST APPLICATIONS</h2> <h3>fprintd-enroll</h3>
<p>Will enroll the user's right index finger into the database.</p> <h3>fprintd-list</h3>
<p>Will list the user's enrolled fingerprints.</p> <h3>fprintd-verify</h3>
<p>Will verify the user's fingerprints against the database.</p> <h3>fprintd-delete</h3>
<p>Will delete the user's right index finger into the database.</p> <h2>AUTHOR</h2>
<p><b>fprintd</b> was written by Bastien Nocera and Daniel Drake.</p> <h2>DIRECTORIES</h2>
<p>By default, fprintd stores the fingerprints in <b>/var/lib/fprint/</b></p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>gnome-control-center</b></dt> 

</dl>
