---
title: "irdb-get(1)"
name: "irdb-get"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irdb-get/"
description: "irdb-get – list, search and download lirc configuration files."
---

<p><b>irdb-get</b> - list, search and download lirc configuration files.</p> <h2>SYNOPSIS</h2>
<p>irdb-get update</p><p>irdb-get find &lt;string&gt;</p><p>irdb-get info &lt;id&gt;</p><p>irdb-get download &lt;id&gt;</p><p>irdb-get list [pattern]</p><p>irdb-get find-driver &lt;string&gt;</p><p>irdb-get yaml-config</p><p>irdb-get &lt;-h|--help|-v|--version&gt;</p><h2>DESCRIPTION</h2>
<p><b>irdb-get</b> can list, search and download lirc remote configuration files. It works by downloading an index file, making all operations besides the actual download local.</p>
<p>Entries in the index are identified by an <i>id</i>. Such an <i>id</i> is on the form <i>dir/remote</i> e. g., <i>x10/ati_remote_wonder_III</i></p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>update</b></dt> 
<dd>Download the index from the remote repository.</dd> 
<dt><b>find</b> &lt;<i>string</i>&gt;</dt> 
<dd>List all entries in the index file matching &lt;string&gt;. Matching is done using regular shell match syntax (i. e., not regex).</dd> 
<dt><b>find-driver</b> &lt;<i>string</i>&gt;</dt> 
<dd>List all entries in the index with a given driver. The matching is exact, no wildcards.</dd> 
<dt><b>info</b> &lt;<i>id</i>&gt;</dt> 
<dd>Print some more info about a given entry.</dd> 
<dt><b>download</b> &lt;<i>id</i>&gt;</dt> 
<dd>Download the configuration file for a given entry. The filename is printed on stdout.</dd> 
<dt><b>list</b> &lt;<i>pattern</i>&gt;</dt> 
<dd>List entries matching &lt;pattern&gt;. &lt;pattern&gt; is on the form dir/remote e. g., <i>x10/ati*</i> or <i>*/ati_remote_wonder* .</i> <p>The first word in the list is something like -RL- where the letters represent:</p> </dd>
</dl> <dl> 
<dt>R</dt> 
<dd>Raw configuration.</dd> 
<dt>T</dt> 
<dd>Remote has timing information i. e., it can be used with generic capture devices.</dd> 
<dt>L</dt> 
<dd>Remote has a lircmd config file.</dd> 
<dt>P</dt> 
<dd>Remote has a photo.</dd>
</dl> 
<dl> 
<dt><b>yaml-config</b></dt> 
<dd>Prints a YAML file on stdout which maps drivers to remote files with corresponding <i>driver</i> attribute. The format is unstable and primarely used by lirc-setup(1).  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> , <b>--help</b></dt> 
<dd>Print help message.  </dd> 
<dt><b>-v</b> , <b>--version</b></dt> 
<dd>Print version info.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LIRC_REMOTES_URL</b></dt> 
<dd>The base URL used when downloading config files, defaults to <i>https://sourceforge.net/p/lirc-remotes/code/ci/master/tree</i>.  </dd> 
<dt><b>LIRC_REMOTES_LIST</b></dt> 
<dd>URL to a file listing all remotes, as created by <a href="/docs/linux/man/1-lirc-lsremotes/">lirc-lsremotes</a>(1). Defaults to <i>http://lirc-remotes.sourceforge.net/remotes.list</i>.  </dd> 
<dt><b>LIRC_IRDB_CACHE_ID</b></dt> 
<dd>If defined, replaces the date otherwise printed in the yaml-config output. Ignored for other commands. Useful for reproducible builds together with <i>XDG_CACHE_HOME</i>.</dd> 
<dt><b>XDG_CACHE_HOME</b></dt> 
<dd>If defined, relocates the cached, downloaded remotes listing file to <i>$XDG_CACHE_HOME/remotes.list</i>, see FILES.   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.cache/remotes.list</b></dt> 
<dd>The index file downloaded on demand or by the update command.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>http://sourceforge.net/projects/lirc-remotes</p>
