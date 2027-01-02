---
title: "idjc-new(1)"
name: "idjc-new"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idjc-new/"
description: "idjc-new – Create a new profile"
---

<p>idjc-new – Create a new profile</p> <h2>SYNOPSIS</h2>
<pre><code>idjc new [-h] [-t template_profile] [-i icon_pathname] [-n nickname]
[-d description_text]
profile_name</code></pre><h2>DESCRIPTION</h2>
<p>Each running instance of <b>idjc</b> requires its own profile and this command will create one. This task can also be achieved using the main application user interface.</p> <h3>Options</h3>
<p><b>-h, --help</b></p>
<p>Show a help message.</p>
<p><b>-t, --templateprofile</b>=PROFILE</p>
<p>PROFILE=an existing profile to copy.</p>
<p><b>-i, --icon-pathname</b>=ICON</p>
<p>ICON=the path to an image file e.g. a .png file.</p>
<p><b>-n, --nickname</b>=NICKNAME</p>
<p>NICKNAME=an alternative name to the profile. Unlike the profile any unicode is permitted.</p>
<p><b>-d, --description</b>=DESC</p>
<p>DESC=some description text. A label for your profile stating what it will be used for.</p> <h3>Requirements</h3>
<p><b>profile_name</b></p>
<p>The name of the new profile. Limited to the letters and digits of the ASCII character set and '_' underscore.</p> <h2>REPORTING BUGS</h2>
<p>Send your bug reports, feature requests, general comments, patches etc. to &lt;http://www.sourceforge.net/projects/idjc&gt;</p>
<p>You will need to make an account in order to post.</p>
<p>Report translation bugs to the appropriate translator whose details can be found in the 'Help/About' section of the <b>idjc</b> main menu.</p> <h2>SEE ALSO</h2>
<p>&lt;http://idjc.sourceforge.net&gt;</p>
<p><b>idjc</b>(1),<b> idjc-run</b>(1),<b> idjc-rm</b>(1)</p>
<p><b>idjc-ls</b>(1),<b> idjc-auto</b>(1),<b> idjc-noauto</b>(1)</p>
<p><b><a href="/docs/linux/man/1-jackd/">jackd</a></b>(1)</p>
