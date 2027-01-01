---
title: "quvirc(5)"
name: "quvirc"
section: "5"
letter: "q"
url: "/docs/linux/man/5-quvirc/"
description: "quvirc – The simple configuration file for the quvi program"
---

<p>quvirc – The simple configuration file for the quvi program</p> <h2>DESCRIPTION</h2>
<p>A quvi configuration file consists of groups of key-value pairs similar to the so called .ini-like configuration files. quvi uses the GLib to parse the configuration. GLib refers to these files as <i>key files</i>, for lack of a better name.</p>
<p>The lines beginning with a <i>#</i> are considered as comments. You can annotate your configuration file using this character. All text after the comment character to the end of the line is ignored.</p>
<p>GKeyFile has some limitations that should be considered when you use a configuration file to configure quvi.</p>
<p>Multiple keys</p>
<p>Each group in each configuration file may contain the same key multiple times, note however that the last key value replaces the previously defined value.</p>
<p>Multiple groups</p>
<p>Configuration files may contain multiple groups with the same file, they are however, merged together.</p>
<p>The syntax of the configuration file is described in detail in the Desktop Entry Specification at http://freedesktop.org/Standards/desktop-entry-spec</p>
<p>GKeyFile is described in detail in the GLib reference documentation at http://developer.gnome.org/glib/stable/glib-Key-value-file-parser.html</p> <h2>PATHS</h2>
<p>The program will by default search the quvirc file from the typical configuration file paths. These paths (order and location) are determined by GLib, based on how it was configured.</p>

<p>•Print the search paths:</p> <pre>$ quvi info --print-config-paths
/usr/share/gnome/quvi/quvirc
/usr/share/gdm/quvi/quvirc
/usr/local/share/quvi/quvirc
/usr/share/quvi/quvirc
/home/legatvs/.local/share/quvi/quvirc
/home/legatvs/.config/quvi/quvirc</pre> <p>Each of the same group variable value read from another quvirc replaces the current value. For example:</p>
 <pre>~/.local/share/quvi/quvirc
[core]
stream = foo
~/.config/quvi/quvirc
[core]
stream = bar</pre> <p>The program would use &quot;bar&quot; as the core.stream value.</p> <h2>EXAMPLES</h2>
<p>A given quvirc could look like:</p>
 <pre>[core]
check-mode-offline = true
print-format = json
subtitle-language = cc_en,tts_en
stream = 480p,720p,best
#verbosity = debug
[dump]
query-metainfo = true
[exec]
enable-stdout = true
external = echo %t,mplayer %u
[get]
output-regex = %t:/\\w|\\s/,%t:s/\\s\\s+/ /
output-name = %t_%i.%e
resume-from = -1
throttle = 500
[http]
#user-agent = foo/1.0
enable-cookies = true</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quvi-info/">quvi-info</a></b>(1), <b><a href="/docs/linux/man/1-quvi-dump/">quvi-dump</a></b>(1), <b><a href="/docs/linux/man/1-quvi-get/">quvi-get</a></b>(1), <b><a href="/docs/linux/man/1-quvi-scan/">quvi-scan</a></b>(1)</p> <h2>FURTHER RESOURCES</h2>
<p>Home</p> <p>http://quvi.sourceforge.net/</p> <p>Development code</p> <p>git://repo.or.cz/quvi-tool.git</p> <p>gitweb</p> <p>http://repo.or.cz/w/quvi-tool.git</p> <h2>AUTHORS</h2>
<p>Toni Gundogdu &lt;legatvs@gmail.com&gt;</p>
<p>Author.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the quvi-devel mailing list &lt;quvi-devel@lists.sourceforge.net&gt; where the development and the maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p> <h2>LICENSE</h2>
<p>quvi is Free Software licensed under the GNU Affero GPLv3+</p> <h2>QUVI</h2>
<p>Part of the <i><a href="/docs/linux/man/1-quvi/">quvi</a>(1)</i> suite</p>
