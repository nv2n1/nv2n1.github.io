---
title: "ambsdtar(8)"
name: "ambsdtar"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ambsdtar/"
description: "ambsdtar – Amanda Application to interface with BSD Tar"
---

<p>ambsdtar – Amanda Application to interface with BSD Tar</p> <h2>DESCRIPTION</h2>
<p>Ambsdtar is an Amanda Application API script. It should not be run by users directly. It uses BSD Tar to backup and restore data.</p>
<p>The <b>diskdevice</b> in the disklist (DLE) must be the directory to backup.</p>
<p>Extracting backup never remove files. If a file where present in the level 0 backup, you removed it, made a level 1 backup, then after extracting both levels, the file will be present.</p> <h2>PROPERTIES</h2>
<p>This section lists the properties that control ambsdtar's functionality. See <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7) for information on application properties and how they are configured.</p>
<p>COMMAND-OPTIONS</p>
<p>If set, theses options are passed asis to gtar. Each option must be a different value of the property. Some option can break how amanda do backup, use it with care.</p><p>Use:</p>
<pre>  property &quot;COMMAND-OPTIONS&quot; &quot;--foo&quot; &quot;bar&quot;</pre>
<p>Do not use:</p>
<pre>  property &quot;COMMAND-OPTIONS&quot; &quot;--foo bar&quot;</pre> <p>DIRECTORY</p> <p>If set, bsdtar will backup from that directory instead of the <i>diskdevice</i> set by the DLE. On restore, the data is restore in that directory instead of the current working directory.</p> <p>SPARSE</p> <p>If &quot;YES&quot;, the default, it use the -S option of bsdtar when restoring to create sparse files.</p> <p>STATE-DIR</p> <p>The directory where ambsdtar stores the database it uses to generate incremental dumps. The default is set when Amanda is built.</p> <p>BSDTAR-PATH</p> <p>The path to the bsdtar binary. The default is set when Amanda is built.</p> <p>ONE-FILE-SYSTEM</p> <p>If &quot;YES&quot; (the default), do not allow bsdtar to cross filesystem boundaries. If &quot;NO&quot;, bsdtar will cross filesystem boundaries. This corresponds to the <i>--one-filesystem</i> option of bsdtar.</p> <p>TAR-BLOCKSIZE</p> <p>Block size of Nx512 bytes (default N=20). This corresponds to the <i>--blocking-factor</i> option of bsdtar.</p> <p>EXIT-HANDLING</p> <p>List which exit status of gtar are good or bad. eg. &quot;1=GOOD 2=BAD&quot;, exit status of 1 will produce a good backup, exit status of 2 will give an error.</p> <p>NORMAL</p> <p>List all regex (POSIX Extended Regular Expression syntax) that are normal output from gtar. These output are in the &quot;FAILED DUMP DETAILS&quot; section of the email report if the dump result is STRANGE or FAILED. Default values:</p>
<pre>  &quot;^could not open conf file&quot;
  &quot;^Elapsed time:&quot;
  &quot;^Throughput&quot;
  &quot;: socket ignored$&quot;
  &quot;: File .* shrunk by [0-9][0-9]* bytes, padding with zeros&quot;
  &quot;: Cannot add file .*: No such file or directory$&quot;
  &quot;: Error exit delayed from previous errors&quot;</pre><p>To treat one of these default patterns differently, specify it explicitly in a different property.</p>
<p>IGNORE</p> <p>List all regex (POSIX Extended Regular Expression syntax) that amanda ignore. These output are never in the email report. Default values:</p>
<pre>  &quot;: Directory is new$&quot;
  &quot;: Directory has been renamed&quot;</pre><p>To treat one of these default patterns differently, specify it explicitly in a different property.</p>
<p>STRANGE</p> <p>List all regex (POSIX Extended Regular Expression syntax) that are strange output from gtar. All gtar output that doesn't match a normal or ignore regex are strange by default. The result of the dump is STRANGE if gtar produce a strange output. These output are in the &quot;FAILED DUMP DETAILS&quot; section of the email report.</p> <p>VERBOSE</p> <p>Default: &quot;NO&quot;. If &quot;YES&quot;, ambsdtar print more verbose debugging message and can leave temporary files in AMANDA_TMPDIR.</p> <h2>INCLUDE AND EXCLUDE LISTS</h2>
<p>This application supplies exclude lists via the <b>GNU-tar</b> <b>--exclude-from</b> option. This option accepts normal shell-style wildcard expressions, using <b>*</b> to match any number of characters and <b>?</b> to match a single character. Character classes are represented with <b>[..]</b>, which will match any of the characters in the brackets. Expressions can be &quot;anchored&quot; to the base directory of the DLE by prefixing them with &quot;./&quot;. Without this prefix, they will match at any directory level. Expressions that begin or end with a &quot;/&quot; will not match anything: to completely exclude a directory, do not include the trailing slash. Example expressions:</p>

<pre>  ./temp-files           # exclude top-level directory entirely
  ./temp-files/          # BAD: does nothing
  /temp-files            # BAD: does nothing
  ./temp-files/*         # exclude directory contents; include directory
  temp-files             # exclude anything named &quot;temp-files&quot;
  generated-*            # exclude anything beginning with &quot;generated-&quot;
  *.iso                  # exclude ISO files
  proxy/local/cache      # exclude &quot;cache&quot; in dir &quot;local&quot; in &quot;proxy&quot;</pre>
<p>Similarly, include expressions are supplied to <b>GNU-tar</b>'s <b>--files-from</b> option. This option ordinarily does not accept any sort of wildcards, but ambsdtar &quot;manually&quot; applies glob pattern matching to include expressions with only one slash. The expressions must still begin with &quot;./&quot;, so this effectively only allows expressions like &quot;./[abc]*&quot; or &quot;./*.txt&quot;.</p> <h2>EXAMPLE</h2>
<pre>  define application-tool app_ambsdtar {
    plugin &quot;ambsdtar&quot;
    property &quot;BSDTAR-PATH&quot; &quot;/bin/bsdtar&quot;
    property &quot;STATE-DIR&quot; &quot;/xxx/yyy&quot;
    property &quot;ONE-FILE-SYSTEM&quot; &quot;YES&quot;
    property &quot;TAR-BLOCKSIZE&quot; &quot;20&quot;
    property &quot;EXIT-HANDLING&quot; &quot;1=GOOD 2=BAD&quot;
    # change a default NORMAL regex to a STRANGE regex.
    property &quot;STRANGE&quot; &quot;: socket ignored$&quot;
    # add three new IGNORE regex
    property &quot;IGNORE&quot; &quot;: Directory is new$&quot;
    property append &quot;IGNORE&quot; &quot;: Directory has been renamed&quot;
    property append &quot;IGNORE&quot; &quot;file changed as we read it$&quot;
  }</pre>
<p>A dumptype using this application might look like:</p>

<pre>  define dumptype ambsdtar_app_dtyp {
    global
    program &quot;APPLICATION&quot;
    application &quot;app_ambsdtar&quot;
  }</pre><p>Note that the <i>program</i> parameter must be set to <i>&quot;APPLICATION&quot;</i> to use the <i>application</i> parameter.</p><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
