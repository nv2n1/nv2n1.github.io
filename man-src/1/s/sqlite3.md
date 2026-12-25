---

title: "sqlite3(1)"
name: "sqlite3"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqlite3/"
description: "sqlite3 – A command line interface for SQLite version 3"
---

<p><b>sqlite3</b> - A command line interface for SQLite version 3</p>
 <h2>SYNOPSIS</h2>
<pre><code>sqlite3 [options] [databasefile]
  [SQL]</code></pre><h2>SUMMARY</h2>
<p><b>sqlite3</b> is a terminal-based front-end to the SQLite library that can evaluate queries interactively and display the results in multiple formats. <b>sqlite3</b> can also be used within shell scripts and other applications to provide batch processing features.</p>
 <h2>DESCRIPTION</h2>
<p>To start a <b>sqlite3</b> interactive session, invoke the <b>sqlite3</b> command and optionally provide the name of a database file. If the database file does not exist, it will be created. If the database file does exist, it will be opened.</p>
<p>For example, to create a new database file named &quot;mydata.db&quot;, create a table named &quot;memos&quot; and insert a couple of records into that table:</p>
<p>$ <b>sqlite3 mydata.db</b> <br/> SQLite version 3.43.0 2023-08-11 17:45:23 <br/> Enter &quot;.help&quot; for usage hints. <br/> sqlite&gt; <b>create table memos(text, priority INTEGER);</b> <br/> sqlite&gt; <b>insert into memos values('deliver project description', 10);</b> <br/> sqlite&gt; <b>insert into memos values('lunch with Christine', 100);</b> <br/> sqlite&gt; <b>select * from memos;</b> <br/> deliver project description|10 <br/> lunch with Christine|100 <br/> sqlite&gt;</p>

<p>If no database name is supplied, the ATTACH sql command can be used to attach to existing or create new database files. ATTACH can also be used to attach to multiple databases within the same interactive session. This is useful for migrating data between databases, possibly changing the schema along the way.</p>
<p>Optionally, a SQL statement or set of SQL statements can be supplied as a single argument. Multiple statements should be separated by semi-colons.</p>
<p>For example:</p>
<p>$ <b>sqlite3 -line mydata.db 'select * from memos where priority &gt; 20;'</b> <br/> text = lunch with Christine <br/> priority = 100</p>

 <h3>SQLITE META-COMMANDS</h3>
<p>The interactive interpreter offers a set of meta-commands that can be used to control the output format, examine the currently attached database files, or perform administrative operations upon the attached databases (such as rebuilding indices). Meta-commands are always prefixed with a dot (.).</p>
<p>A list of available meta-commands can be viewed at any time by issuing the '.help' command. For example:</p>
<p>sqlite&gt; <b>.help</b></p>
<pre></pre>
<p>The available commands differ by version and build options, so they are not listed here. Please refer to your local copy for all available options.</p>

 <h2>INIT FILE</h2>
<p><b>sqlite3</b> reads an initialization file to set the configuration of the interactive environment. Throughout initialization, any previously specified setting can be overridden. The sequence of initialization is as follows:</p>
<p>o The default configuration is established as follows:</p>

<pre>mode            = LIST
separator       = &quot;|&quot;
main prompt     = &quot;sqlite&gt; &quot;
continue prompt = &quot;   ...&gt; &quot;

</pre>
<p>o If the environment variable XDG_CONFIG_HOME is set then <b>${XDG_CONFIG_HOME}/sqlite3/sqliterc</b> is checked, else <b>~/.config/sqlite3/sqliterc</b> is checked. If the selected file does not exist then the fallback of <b>~/.sqliterc</b> is used. It should generally only contain meta-commands.</p>
<p>o If the -init option is present, the specified file is processed.</p>
<p>o All other command line options are processed.</p>
 <h2>HISTORY FILE</h2>
<p><b>sqlite3</b> may be configured to use a history file to save SQL statements and meta-commands entered interactively. These statements and commands can be retrieved, edited and, reused at the main and continue prompts. If the environment variable <b>SQLITE_HISTORY</b> is set, it will be used as the name of the history file, whether it already exists or not. If it is not set but the XDG_STATE_HOME environment variable is then <b>${XDG_STATE_HOME}/sqlite_history</b> is used. If XDG_STATE_HOME is not set then <b>~/.local/state/sqlite_history</b> is used. If the selected file does not exist then <b>~/.sqlite_history</b> will be used as the history file. If any history file is found, it will be written if the shell exits interactive mode normally, regardless of whether it existed previously, though saving will silently fail if the history file's directory does not exist.</p> <h2>SEE ALSO</h2>
<p>https://sqlite.org/cli.html <br/> https://sqlite.org/fiddle (a WebAssembly build of the CLI app) <br/> The sqlite3-doc package.</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Andreas Rottmann &lt;rotty@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was subsequently revised by Bill Bumgarner &lt;bbum@mac.com&gt;, Laszlo Boszormenyi &lt;gcs@debian.hu&gt;, and the sqlite3 developers.</p>
