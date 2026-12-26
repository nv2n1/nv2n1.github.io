---

title: "aa-enabled(1)"
name: "aa-enabled"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aa-enabled/"
description: "aa-enabled – test whether AppArmor is enabled"
---

<p>aa-enabled – test whether AppArmor is enabled</p> <h2>SYNOPSIS</h2>
<pre><code>aa-enabled [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-enabled</b> is used to determine if AppArmor is enabled.</p> <h2>OPTIONS</h2>
<p><b>aa-enabled</b> accepts the following arguments:</p>
<dl> 
<dt>-h, --help</dt> 
<dd>Display a brief usage guide.</dd> 
<dt>-q, --quiet</dt> 
<dd>Do not output anything to stdout. This option is intended to be used by scripts that simply want to use the exit code to determine if AppArmor is enabled.</dd> 
<dt>-x, --exclusive</dt> 
<dd>Require AppArmor to have exclusive access to shared LSM interfaces to be considered enabled.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Upon exiting, <b>aa-enabled</b> will set its exit status to the following values:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>if AppArmor is enabled.</dd> 
<dt><b>1</b></dt> 
<dd>if AppArmor is not enabled/loaded.</dd> 
<dt><b>2</b></dt> 
<dd>intentionally not used as an <b>aa-enabled</b> exit status.</dd> 
<dt><b>3</b></dt> 
<dd>if the AppArmor control files aren't available under /sys/kernel/security/.</dd> 
<dt><b>4</b></dt> 
<dd>if <b>aa-enabled</b> doesn't have enough privileges to read the apparmor control files.</dd> 
<dt><b>10</b></dt> 
<dd>AppArmor is enabled but does not have access to shared LSM interfaces.</dd> 
<dt><b>64</b></dt> 
<dd>if any unexpected error or condition is encountered.</dd>
</dl> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa_is_enabled</b>(2), and &lt;https://wiki.apparmor.net&gt;.</p>
