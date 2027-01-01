---

title: "flamerobin(1)"
name: "flamerobin"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flamerobin/"
description: "flamerobin – management and data manipulation tool for the Firebird DBMS"
---

<p><code>flamerobin</code> – management and data manipulation tool for the Firebird DBMS</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>flamerobin</code></td> <td>[<code>-h</code> <var>directory</var> | <code>--home</code>=<var>directory</var>] [<code>-uh</code> <var>directory</var> | <code>--user-home</code>=<var>directory</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>flamerobin</code> is a graphical frontend to the Firebird DBMS. It is small and simple, yet offers all the basic features needed to create and manipulate databases, execute queries and perform administrative tasks.</p>
<p>This manual page only documents the run-time options and environment of <code>flamerobin</code>. Information about using the GUI may be obtained by selecting the Help -&gt; Manual menu item once the application is running.</p>
<p><code>flamerobin</code> uses two directory hierarchies for its normal operation. The <i>data directory</i> contains the templates for property pages, the default configuration and the on-line documentation grouped into three sub-directories as follows:</p>

<dl> 
<dt>conf-defs</dt> 
<dd>default configuration</dd> 
<dt>docs</dt> 
<dd>on-line documentation</dd> 
<dt>html-templates</dt> 
<dd>templates for property pages</dd>
</dl>
<p>The <i>user home directory</i> contains the per-user configuration, comprising three entries:</p>

<dl> 
<dt>fr_databases.conf</dt> 
<dd>this file stores the user's registered databases.</dd> 
<dt>fr_settings.conf</dt> 
<dd>this file stores the user's preferences related to the <code>flamerobin</code> GUI.</dd> 
<dt>history</dt> 
<dd>this directory holds the SQL statement history, one item per file.</dd>
</dl>
<p><code>flamerobin</code> accepts several options, which are described as follows:</p>

<dl> 
<dt><code>-h</code> <var>directory</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--home</code>=<var>directory</var></dt> 
<dd>Use <var>directory</var> as the <i>data directory</i> (but see ENVIRONMENT below).  </dd> 
<dt><code>-uh</code> <var>directory</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--user-home</code>=<var>directory</var></dt> 
<dd>Use <var>directory</var> as the <i>user home directory</i> (but see ENVIRONMENT and CAVEATS below).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>FR_HOME</code></dt> 
<dd>Specifies an alternate location for the <code>flamerobin</code> <i>data directory</i>. <p>If both <code>-h</code> (or <code>--home</code>) and this environment variable are set, the command line argument takes precedence.</p> </dd> 
<dt><code>FR_USER_HOME</code></dt> 
<dd>Specifies an alternate location for the <code>flamerobin</code> <i>user home directory</i>. <p>If both <code>-uh</code> (or <code>--user-home</code>) and this environment variable are set, the command line argument takes precedence.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/share/flamerobin</dt> 
<dd>The default <code>flamerobin</code> <i>data directory</i>.</dd> 
<dt>~/.flamerobin</dt> 
<dd>The default <code>flamerobin</code> <i>user home directory</i>.</dd>
</dl> <h2>AUTHORS</h2>
<p><code>flamerobin</code> was written by The FlameRobin Development Team ⟨http://www.flamerobin.org/⟩.</p> <h2>CAVEATS</h2>
<p><code>flamerobin</code> only writes files under the <i>user home directory</i>. If <code>flamerobin</code> is configured so that this directory and the files contained therein are shared among several users or concurrent instances of <code>flamerobin</code>, no precaution is taken to avoid overwriting settings created by other users or other application instances.</p> <h2>NOTES</h2>
<p>The specification of the <i>data directory</i> and the <i>user home directory</i> (regardless of whether they occur in the environment or on the command line) may be the literal string “$app” which translates to a common data folder determined at compilation time, or “$user” which translates to the user local data directory. These options currently have effect only on Windows platform.</p>
