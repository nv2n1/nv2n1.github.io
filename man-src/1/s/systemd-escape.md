---

title: "systemd-escape(1)"
name: "systemd-escape"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-escape/"
description: "systemd-escape – Escape strings for usage in systemd unit names"
---

<p>systemd-escape – Escape strings for usage in systemd unit names</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-escape [OPTIONS...] [STRING...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-escape</b> may be used to escape strings for inclusion in systemd unit names. The command may be used to escape and to undo escaping of strings.</p>
<p>The command takes any number of strings on the command line, and will process them individually, one after another. It will output them separated by spaces to stdout.</p>
<p>By default, this command will escape the strings passed, unless <b>--unescape</b> is passed which results in the inverse operation being applied. If <b>--mangle</b> is given, a special mode of escaping is applied instead, which assumes the string is already escaped but will escape everything that appears obviously non-escaped.</p>
<p>For details on the escaping and unescaping algorithms see the relevant section in <b>systemd.unit</b>(5).</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--suffix=</b></p>
<p>Appends the specified unit type suffix to the escaped string. Takes one of the unit types supported by systemd, such as &quot;service&quot; or &quot;mount&quot;. May not be used in conjunction with <b>--template=</b>, <b>--unescape</b> or <b>--mangle</b>.</p><p>Added in version 216.</p> <p><b>--template=</b></p>
<p>Inserts the escaped strings in a unit name template. Takes a unit name template such as foobar@.service. With <b>--unescape</b>, expects instantiated unit names for this template and extracts and unescapes just the instance part. May not be used in conjunction with <b>--suffix=</b>, <b>--instance</b> or <b>--mangle</b>.</p><p>Added in version 216.</p> <p><b>--path</b>, <b>-p</b></p>
<p>When escaping or unescaping a string, assume it refers to a file system path. This simplifies the path (leading, trailing, and duplicate &quot;/&quot; characters are removed, no-op path &quot;.&quot; components are removed, and for absolute paths, leading &quot;..&quot; components are removed). After the simplification, the path must not contain &quot;..&quot;.</p><p>This is particularly useful for generating strings suitable for unescaping with the &quot;%f&quot; specifier in unit files, see <b>systemd.unit</b>(5).</p>
<p>Added in version 216.</p> <p><b>--unescape</b>, <b>-u</b></p>
<p>Instead of escaping the specified strings, undo the escaping, reversing the operation. May not be used in conjunction with <b>--suffix=</b> or <b>--mangle</b>.</p><p>Added in version 216.</p> <p><b>--mangle</b>, <b>-m</b></p>
<p>Like <b>--escape</b>, but only escape characters that are obviously not escaped yet, and possibly automatically append an appropriate unit type suffix to the string. May not be used in conjunction with <b>--suffix=</b>, <b>--template=</b> or <b>--unescape</b>.</p><p>Added in version 216.</p> <p><b>--instance</b></p>
<p>With <b>--unescape</b>, unescape and print only the instance part of an instantiated unit name template. Results in an error for an uninstantiated template like ssh@.service or a non-template name like ssh.service. Must be used in conjunction with <b>--unescape</b> and may not be used in conjunction with <b>--template</b>.</p><p>Added in version 240.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXAMPLES</h2>
<p>To escape a single string:</p>
 <pre>$ systemd-escape 'Hallöchen, Meister'
Hall\xc3\xb6chen\x2c\x20Meister</pre> <p>To undo escaping on a single string:</p>
 <pre>$ systemd-escape -u 'Hall\xc3\xb6chen\x2c\x20Meister'
Hallöchen, Meister</pre> <p>To generate the mount unit for a path:</p>
 <pre>$ systemd-escape -p --suffix=mount &quot;/tmp//waldi/foobar/&quot;
tmp-waldi-foobar.mount</pre> <p>To generate instance names of three strings:</p>
 <pre>$ systemd-escape --template=systemd-nspawn@.service 'My Container 1' 'containerb' 'container/III'
systemd-nspawn@My\x20Container\x201.service systemd-nspawn@containerb.service systemd-nspawn@container-III.service</pre> <p>To extract the instance part of an instantiated unit:</p>
 <pre>$ systemd-escape -u --instance 'systemd-nspawn@My\x20Container\x201.service'
My Container 1</pre> <p>To extract the instance part of an instance of a particular template:</p>
 <pre>$ systemd-escape -u --template=systemd-nspawn@.service 'systemd-nspawn@My\x20Container\x201.service'
My Container 1</pre> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.unit</b>(5), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p>
