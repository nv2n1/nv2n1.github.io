---
title: "ace(1)"
name: "ace"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ace/"
description: "ace – Interactive Perl client for ACEDB"
---

<p>ace – Interactive Perl client for ACEDB</p> <h2>SYNOPSIS</h2>
<pre><code>ace [options] [URL]</code></pre><h2>DESCRIPTION</h2><p> AcePerl is an object-oriented Perl interface for the AceDB <br/> database. It provides functionality for connecting to remote AceDB <br/> databases, performing queries, fetching ACE objects, and updating <br/> databases. The programmer's API is compatible with the JADE Java API, <br/> and interoperable with the API used by BoulderIO.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-host</b> &lt;hostname&gt;</dt> 
<dd>Server host (localhost)</dd> 
<dt><b>-port</b> &lt;port&gt;</dt> 
<dd>Server port (200005)</dd> 
<dt><b>-path</b> &lt;db path&gt;</dt> 
<dd>Local database path (no default)</dd> 
<dt><b>-url</b></dt> 
<dd>&lt;url&gt; Server URL (see below</dd> 
<dt><b>-login</b> &lt;user&gt;</dt> 
<dd>Username</dd> 
<dt><b>-pass</b> &lt;pass&gt;</dt> 
<dd>Password</dd> 
<dt><b>-tcsh</b></dt> 
<dd>Use T-shell completion mode</dd> 
<dt><b>-save</b></dt> 
<dd>Save database updates automatically</dd> 
<dt><b>-exec</b> &lt;command&gt;</dt> 
<dd>Run a command and quit</dd>
</dl>
<p>Respects the environment variables $ACEDB_HOST and $ACEDB_PORT, if present. You can edit the command line using the cursor keys and emacs style key bindings. Use up and down arrows (or ^P, ^N) to access the history. The tab key completes partial commands. In tcsh mode, the tab key cycles among the completions, otherwise pressing the tab key a second time lists all the possibilities.</p>
<p>You may use multiple <b>-exec</b> switches to run a sequence of commands, or separate multiple commands in a single string by semicolons:</p>
<dl> 
 
<dd>ace.pl <b>-e</b> 'find Author Thierry-Mieg*' <b>-e</b> 'show' ace.pl <b>-e</b> 'find Author Thierry-Mieg*; show'</dd>
</dl> <h3>Server URLs:</h3>
<dl> 
<dt>rpcace://hostname:port</dt> 
<dd>RPC server</dd> 
<dt>sace://hostname:port</dt> 
<dd>Socket server</dd> 
<dt>tace:/path/to/database</dt> 
<dd>Local database</dd> 
<dt><i>/path/to/database</i></dt> 
<dd>Local database</dd>
<dd>Usernames can be provided as sace://user@hostname:port</dd></dl>
<p>Name &quot;readline::rl_special_prefixes&quot; used only once: possible typo at ./ace line 161. Unknown option: version Usage: ./ace [options] [URL] Interactive Perl client for ACEDB</p> <h3>Options (can be abbreviated):</h3>
<dl> 
<dt><b>-host</b> &lt;hostname&gt;</dt> 
<dd>Server host (localhost)</dd> 
<dt><b>-port</b> &lt;port&gt;</dt> 
<dd>Server port (200005)</dd> 
<dt><b>-path</b> &lt;db path&gt;</dt> 
<dd>Local database path (no default)</dd> 
<dt><b>-url</b></dt> 
<dd>&lt;url&gt; Server URL (see below</dd> 
<dt><b>-login</b> &lt;user&gt;</dt> 
<dd>Username</dd> 
<dt><b>-pass</b> &lt;pass&gt;</dt> 
<dd>Password</dd> 
<dt><b>-tcsh</b></dt> 
<dd>Use T-shell completion mode</dd> 
<dt><b>-save</b></dt> 
<dd>Save database updates automatically</dd> 
<dt><b>-exec</b> &lt;command&gt;</dt> 
<dd>Run a command and quit</dd>
</dl>
<p>Respects the environment variables $ACEDB_HOST and $ACEDB_PORT, if present. You can edit the command line using the cursor keys and emacs style key bindings. Use up and down arrows (or ^P, ^N) to access the history. The tab key completes partial commands. In tcsh mode, the tab key cycles among the completions, otherwise pressing the tab key a second time lists all the possibilities.</p>
<p>You may use multiple <b>-exec</b> switches to run a sequence of commands, or separate multiple commands in a single string by semicolons:</p>
<dl> 
 
<dd>ace.pl <b>-e</b> 'find Author Thierry-Mieg*' <b>-e</b> 'show' ace.pl <b>-e</b> 'find Author Thierry-Mieg*; show'</dd>
</dl> <h3>Server URLs:</h3>
<dl> 
<dt>rpcace://hostname:port</dt> 
<dd>RPC server</dd> 
<dt>sace://hostname:port</dt> 
<dd>Socket server</dd> 
<dt>tace:/path/to/database</dt> 
<dd>Local database</dd> 
<dt><i>/path/to/database</i></dt> 
<dd>Local database</dd>
<dd>Usernames can be provided as sace://user@hostname:port</dd></dl> <h2>AUTHOR</h2>
<p>This manual page was created using help2man for the Debian distribution by Andreas Tille &lt;tille@debian.org&gt;. It can be used freely for any other distribution.</p>
