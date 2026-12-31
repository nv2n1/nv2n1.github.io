---

title: "fsvs(1)"
name: "fsvs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsvs/"
description: "Commands and command line parameters –"
---

<p>Commands and command line parameters –</p>
<p>fsvs is a client for subversion repositories; it is designed for fast versioning of big directory trees. fsvs is a client for subversion repositories; it is designed for fast versioning of big directory trees.</p>
 <h2>SYNOPSIS</h2>
<p>fsvs command [options] [args]</p><p>The following commands are understood by FSVS:</p><h2>Local configuration and information:</h2>
<dl> 
<dt><b></b><b>urls</b><b></b><b></b></dt> 
<dd>Define working copy base directories by their URL(s)<b></b></dd> 
<dt><b></b><b>status</b><b></b><b></b></dt> 
<dd>Get a list of changed entries<b></b></dd> 
<dt><b></b><b>info</b><b></b><b></b></dt> 
<dd>Display detailed information about single entries<b></b></dd> 
<dt><b></b><b>log</b><b></b><b></b></dt> 
<dd>Fetch the log messages from the repository<b></b></dd> 
<dt><b></b><b>diff</b><b></b><b></b></dt> 
<dd>Get differences between files (local and remote)<b></b></dd> 
<dt><b></b><b>copyfrom-detect</b><b></b><b></b></dt> 
<dd>Ask FSVS about probably copied/moved/renamed entries; see <b>cp</b><b></b></dd>
</dl> <h2>Defining which entries to take:</h2>
<dl> 
<dt><b></b><b>ignore</b><b> and </b><b>rign</b><b></b><b></b></dt> 
<dd>Define ignore patterns<b></b></dd> 
<dt><b></b><b>unversion</b><b></b><b></b></dt> 
<dd>Remove entries from versioning<b></b></dd> 
<dt><b></b><b>add</b><b></b><b></b></dt> 
<dd>Add entries that would be ignored<b></b></dd> 
<dt><b></b><b>cp</b><b>, </b><b>mv</b><b></b><b></b></dt> 
<dd>Tell FSVS that entries were copied<b></b></dd>
</dl> <h2>Commands working with the repository:</h2>
<dl> 
<dt><b></b><b>commit</b><b></b><b></b></dt> 
<dd>Send changed data to the repository<b></b></dd> 
<dt><b></b><b>update</b><b></b><b></b></dt> 
<dd>Get updates from the repository<b></b></dd> 
<dt><b></b><b>checkout</b><b></b><b></b></dt> 
<dd>Fetch some part of the repository, and register it as working copy<b></b></dd> 
<dt><b></b><b>cat</b><b></b><b></b></dt> 
<dd>Get a file from the directory <b></b></dd> 
<dt><b></b><b>revert</b><b></b><b> and </b><b>uncp</b><b></b><b></b><b></b></dt> 
<dd>Undo local changes and entry markings<b> </b></dd> 
<dt><b></b><b>remote-status</b><b></b><b></b><b></b></dt> 
<dd>Ask what an <b>update</b> would bring<b> </b></dd>
</dl> <h2>Property handling:</h2>

<dl> 
<dt><b></b><b>prop-set</b><b></b><b></b></dt> 
<dd>Set user-defined properties<b></b></dd> 
<dt><b></b><b>prop-get</b><b></b><b></b></dt> 
<dd>Ask value of user-defined properties<b></b></dd> 
<dt><b></b><b>prop-list</b><b></b><b></b></dt> 
<dd>Get a list of user-defined properties<b></b></dd>
</dl>
<p><b></b></p> <h2>Additional commands used for recovery and debugging:</h2>

<dl> 
<dt><b></b><b>export</b><b></b><b></b></dt> 
<dd>Fetch some part of the repository<b></b></dd> 
<dt><b></b><b>sync-repos</b><b></b><b></b></dt> 
<dd>Drop local information about the entries, and fetch the current list from the repository.<b></b></dd>
</dl>
<p><b></b></p>

<p><b>Note:</b></p>
<p>Multi-url-operations are relatively new; there might be rough edges.</p>
<p>The <b>return code</b> is 0<b> for success, or 2</b> for an error. 1<b> is returned if the option </b><b>Checking for changes in a script</b><b> is used, and changes are found; see also </b><b>Filtering entries</b><b>.</b><b></b></p> <h2>Universal options</h2> <h3>-V -- show version</h3>
<p> -V<b> makes FSVS print the version and a copyright notice, and exit.</b></p> <h3>-d and -D -- debugging</h3>
<p> If FSVS was compiled using --enable-debug<b> you can enable printing of debug messages (to STDOUT</b>) with -d<b>. Per default all messages are printed; if you're only interested in a subset, you can use -D</b> <i>start-of-function-name</i>.</p>

<pre>      fsvs -d -D waa_ status
</pre>
<p> <br/> would call the <i>status</i> action, printing all debug messages of all WAA functions - waa__init<i>, waa__open</i>, etc.<i></i></p>
<p> For more details on the other debugging options <b>debug_output</b> and <b>debug_buffer</b> please see the options list.<b></b></p> <h3>-N, -R -- recursion</h3>
<p> The -N<b> and -R</b> switches in effect just decrement/increment a counter; the behaviour is chosen depending on that. So a command line of -N -N -N -R -R<b> is equivalent to -3 +2 = -1</b>, this results in -N<b>.</b></p> <h3>-q, -v -- verbose/quiet</h3>
<p> -v/-q set/clear verbosity flags, and so give more/less output.<b></b><b></b><b></b></p>
<p> Please see <b>the verbose option</b> for more details.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>-C -- checksum</h3>
<p> -C<b> chooses to use more change detection checks; please see </b><b>the change_check option</b><b> for more details.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>-f -- filter entries</h3>
<p> This parameter allows one to do a bit of filtering of entries, or, for some operations, modification of the work done on given entries.<b></b><b></b><b></b></p>
<p> It requires a specification at the end, which can be any combination of any<b>, text</b>, new<b>, deleted</b> (or removed<b>), meta</b>, mtime<b>, group</b>, mode<b>, changed</b> or owner<b>; default</b> or def<b> use the default value.</b><b></b><b></b></p>
<p> By giving eg. the value text<b>, with a </b><b>status</b><b> action only entries that are new or changed are shown; with mtime</b><b>,group only entries whose group or modification time has changed are printed.</b><b></b><b></b><b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>Please see <b>Change detection</b> for some more information.</p><p>If an entry gets replaced with an entry of a different type (eg. a directory gets replaced by a file), that counts as deleted<b> </b><b>and</b><b> new</b><b>.</b></p> <p>If you use -v<b>, it's used as a any</b> internally.<b></b><b></b><b></b></p>
<p> If you use the string none<b>, it resets the bitmask to </b><b>no</b><b> entries shown; then you can built a new mask. So owner</b><b>,none,any,none,delete would show deleted entries. If the value after all commandline parsing is none</b><b>, it is reset to the default.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>-W warning=action -- set warnings</h3>
<p> Here you can define the behaviour for certain situations that should not normally happen, but which you might encounter.<b></b><b></b><b></b></p>
<p> The general format here is <i>specification</i> = <i>action</i>, where <i>specification</i> is a string matching the start of at least one of the defined situations, and <i>action</i> is one of these:</p>
<ul> <li><i>once</i> to print only a single warning,</li> <li><i>always</i> to print a warning message <b>every</b> time,</li> <li><i>stop</i> to abort the program,</li> <li><i>ignore</i> to simply ignore this situation, or</li> <li><i>count</i> to just count the number of occurrences.</li>
</ul>
<p><i></i><i></i><i></i></p>
<p> If <i>specification</i> matches more than one situation, all of them are set; eg. for <i>meta=ignore</i> all of <i>meta-mtime</i>, <i>meta-user</i> etc. are ignored.<i></i><i></i><i></i></p>
<p> If at least a single warning that is <b>not</b> ignored is encountered during the program run, a list of warnings along with the number of messages it would have printed with the setting <i>always</i> is displayed, to inform the user of possible problems.<i></i><i></i><i></i></p>
<p> The following situations can be handled with this: <i>meta-mtime</i>, <i>meta-user</i>, <i>meta-group</i>, <i>meta-umask</i> These warnings are issued if a meta-data property that was fetched from the repository couldn't be parsed. This can only happen if some other program or a user changes properties on entries. <br/> In this case you can use -Wmeta=always<i> or -Wmeta=count</i>, until the repository is clean again.</p>
<p><i>no-urllist</i> This warning is issued if a <b>info</b> action is executed, but no URLs have been defined yet.</p>
<p><i>charset-invalid</i> If the function <a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a>(3)<i> couldn't return the name of the current character encoding, a default of UTF-8 is used. You might need that for a minimal system installation, eg. on recovery.</i></p>
<p><i>chmod-eperm</i>, <i>chown-eperm</i> If you update a working copy as normal user, and get to update a file which has another owner but which you may modify, you'll get errors because neither the user, group, nor mode can be set. <br/> This way you can make the errors non-fatal.</p>
<p><i>chmod-other</i>, <i>chown-other</i> If you get another error than EPERM<i> in the situation above, you might find these useful.</i></p>
<p><i>mixed-rev-wc</i> If you specify some revision number on a <b>revert</b>, it will complain that mixed-revision working copies are not allowed. <br/> While you cannot enable mixed-revision working copies (I'm working on that) you can avoid being told every time.</p>
<p><i>propname-reserved</i> It is normally not allowed to set a property with the <b>prop-set</b> action with a name matching some reserved prefixes.</p>
<p> <br/> <i>ignpat-wcbase</i> This warning is issued if an <b>absolute ignore </b> pattern' does not match the working copy base directory. \n <br/> See \ref ignpat_shell_abs 'absolute shell patterns&quot; for more details.</p>
<p><i>diff-status</i> GNU diff has defined that it returns an exit code 2 in case of an error; sadly it returns that also for binary files, so that a simply fsvs diff some-binary-file text-file<i> would abort without printing the diff for the second file.</i> <br/> <i> Because of this FSVS currently ignores the exit status of diff per default, but this can be changed by setting this option to eg. </i><i>stop</i><i>.</i></p>
<p><i></i><i></i><i></i></p>
<p> Also an environment variable FSVS_WARNINGS is used and parsed; it is simply a whitespace-separated list of option specifications.<i></i><i></i><i></i></p>
<p> <i></i><i></i><i></i></p> <h3>-u URLname[@revision[:revision]] -- select URLs</h3>
<p> Some commands can be reduced to a subset of defined URLs; the <b>update</b> command is a example.<b></b><b></b><b></b></p>
<p> If you have more than a single URL in use for your working copy, update<b> normally updates </b><b>all</b><b> entries from </b><b>all</b><b> URLs. By using this parameter you can tell FSVS to update only the specified URLs.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> The parameter can be used repeatedly; the value can have multiple URLs, separated by whitespace or one of ',;'<b>.</b><b></b><b></b></p>

<pre>   fsvs up -u base_install,boot@32 -u gcc
</pre>
<p><b></b><b></b><b></b></p>
<p> This would get HEAD<b> of base_install</b> and gcc<b>, and set the target revision of the boot</b> URL <b>for this command</b> at 32.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>-o [name[=value]] -- other options</h3>
<p> This is used for setting some seldom used option, for which default can be set in a configuration file (to be implemented, currently only command-line).<b></b><b></b><b></b></p>
<p> For a list of these please see <b>Further options for FSVS.</b>.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h2>Signals</h2>
<p> If you have a running FSVS, and you want to change its verbosity, you can send the process either SIGUSR1<b> (to make it more verbose) or SIGUSR2</b> (more quiet).<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>add</h2>

<pre> fsvs add [-u URLNAME] PATH [PATH...]
</pre>
<p><b></b><b></b><b></b></p>
<p> With this command you can explicitly define entries to be versioned, even if they have a matching ignore pattern. They will be sent to the repository on the next commit, just like other new entries, and will therefore be reported as <i>New</i> .<i></i><i></i><i></i></p>
<p> The -u<i> option can be used if you're have more than one URL defined for this working copy and want to have the entries pinned to the this URL.</i><i></i><i></i></p>
<p> <i></i><i></i><i></i></p> <h3>Example</h3>
<p> Say, you're versioning your home directory, and gave an ignore pattern of ./.*<i> to ignore all .*</i> entries in your home-directory. Now you want .bashrc<i>, .ssh/config</i>, and your complete .kde3-tree<i> saved, just like other data.</i><i></i><i></i></p>
<p> So you tell fsvs to not ignore these entries:</p>

<pre>    fsvs add .bashrc .ssh/config .kde3
</pre>
<p> <br/> Now the entries below .kde3<i> would match your earlier ./.*</i> pattern (as a match at the beginning is sufficient), so you have to insert a negative ignore pattern (a <i>take</i> pattern):</p>

<pre>    fsvs ignore prepend t./.kde3
</pre>
<p> <br/> Now a fsvs st<i> would show your entries as </i><i>New</i><i> , and the next commit will send them to the repository.</i><i></i><i></i><i></i><i></i><i></i></p>
<p><i></i><i></i><i></i></p> <h2>unversion</h2>

<pre> fsvs unversion PATH [PATH...]
</pre>
<p><i></i><i></i><i></i></p>
<p> This command flags the given paths locally as removed. On the next commit they will be deleted in the repository, and the local information of them will be removed, but not the entries themselves. So they will show up as <i>New</i> again, and you get another chance at ignoring them.<i></i><i></i><i></i></p>
<p> <i></i><i></i><i></i></p> <h3>Example</h3>
<p> Say, you're versioning your home directory, and found that you no longer want .bash_history<i> and .sh_history</i> versioned. So you do</p>

<pre>    fsvs unversion .bash_history .sh_history
</pre>
<p> <br/> and these files will be reported as d<i> (will be deleted, but only in the repository).</i><i></i><i></i></p>
<p> Then you do a</p>

<pre>    fsvs commit
</pre>
<p><i></i><i></i><i></i></p>
<p> Now fsvs would report these files as New<i> , as it does no longer know anything about them; but that can be cured by</i></p>

<pre>    fsvs ignore './.*sh_history'
</pre>
<p> <br/> Now these two files won't be shown as <i>New</i> , either.<i></i><i></i><i></i></p>
<p> The example also shows why the given paths are not just entered as separate ignore patterns - they are just single cases of a (probably) much broader pattern.<i></i><i></i><i></i></p>

<p><b>Note:</b></p>
<p>If you didn't use some kind of escaping for the pattern, the shell would expand it to the actual filenames, which is (normally) not what you want.</p>
<p><b></b><b></b><b></b></p> <h2>_build_new_list</h2>
<p> This is used mainly for debugging. It traverses the filesystem and builds a new entries file. In production it should not be used; as neither URLs nor the revision of the entries is known, information is lost by calling this function!<b></b><b></b><b></b></p>
<p> Look at <b>sync-repos</b>.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>delay</h2>
<p> This command delays execution until time has passed at least to the next second after writing the data files used by FSVS (<b>dir</b> and <b>urls</b>).<b></b><b></b><b></b></p>
<p> This command is for use in scripts; where previously the <b>delay</b> option was used, this can be substituted by the given command followed by the delay<b> command.</b><b></b><b></b></p>
<p> The advantage against the <b>delay</b> option is that read-only commands can be used in the meantime.<b></b><b></b><b></b></p>
<p> An example:</p>

<pre>   fsvs commit /etc/X11 -m 'Backup of X11'
   ... read-only commands, like 'status'
   fsvs delay /etc/X11
   ... read-write commands, like 'commit'
</pre>
<p><b></b><b></b><b></b></p>
<p> The optional path can point to any path in the WC.<b></b><b></b><b></b></p>
<p> In the testing framework it is used to save a bit of time; in normal operation, where FSVS commands are not so tightly packed, it is normally preferable to use the <b>delay</b> option.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>cat</h2>

<pre> fsvs cat [-r rev] path
</pre>
<p><b></b><b></b><b></b></p>
<p> Fetches a file repository, and outputs it to STDOUT<b>. If no revision is specified, it defaults to BASE, ie. the current local revision number of the entry.</b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>checkout</h2>

<pre> fsvs checkout [path] URL [URLs...]
</pre>
<p><b></b><b></b><b></b></p>
<p> Sets one or more URLs for the current working directory (or the directory path<b>), and does an </b><b>checkout</b><b> of these URLs.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> Example:</p>

<pre> fsvs checkout . http://svn/repos/installation/machine-1/trunk
</pre>
<p><b></b><b></b><b></b></p>
<p> The distinction whether a directory is given or not is done based on the result of URL-parsing -- if it looks like an URL, it is used as an URL. <br/> Please mind that at most a single path is allowed; as soon as two non-URLs are found an error message is printed.<b></b><b></b><b></b></p>
<p> If no directory is given, '.'<b> is used; this differs from the usual subversion usage, but might be better suited for usage as a recovery tool (where versioning /</b> is common). Opinions welcome.<b></b><b></b><b></b></p>
<p> The given path<b> must exist, and </b><b>should</b><b> be empty -- FSVS will abort on conflicts, ie. if files that should be created already exist.</b> <br/> <b> If there's a need to create that directory, please say so; patches for some parameter like -p</b><b> are welcome.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> For a format definition of the URLs please see the chapter <b>Format of URLs</b> and the <b>urls</b> and <b>update</b> commands.<b></b><b></b><b></b></p>
<p> Furthermore you might be interested in <b>Using an alternate root directory</b> and <b>Recovery for a non-booting system</b>.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>commit</h2>

<pre> fsvs commit [-m 'message'|-F filename] [-v] [-C [-C]] [PATH [PATH ...]]
</pre>
<p><b></b><b></b><b></b></p>
<p> Commits (parts of) the current state of the working copy into the repository.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>Example</h3>
<p> The working copy is /etc<b> , and it is set up and committed already.</b> <br/> <b> Then /etc/hosts</b> and /etc/inittab<b> got modified. Since these are non-related changes, you'd like them to be in separate commits.</b><b></b><b></b></p>
<p> So you simply run these commands:</p>

<pre> fsvs commit -m 'Added some host' /etc/hosts
 fsvs commit -m 'Tweaked default runlevel' /etc/inittab
</pre>
<p><b></b><b></b><b></b></p>
<p> If the current directory is /etc<b> you could even drop the /etc/</b> in front, and use just the filenames.<b></b><b></b><b></b></p>
<p> Please see <b>status</b> for explanations on -v<b> and -C</b> . <br/> For advanced backup usage see also <b>the </b> commit-pipe property&quot;.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h2>cp</h2>

<pre> fsvs cp [-r rev] SRC DEST
 fsvs cp dump
 fsvs cp load
</pre>
<p><b></b><b></b><b></b></p>
<p> The copy<b> command marks DEST</b> as a copy of SRC<b> at revision rev</b>, so that on the next commit of DEST<b> the corresponding source path is sent as copy source.</b><b></b><b></b></p>
<p> The default value for rev<b> is BASE</b>, ie. the revision the SRC<b> (locally) is at.</b><b></b><b></b></p>
<p> Please note that this command works <b>always</b> on a directory <b>structure</b> - if you say to copy a directory, the <b>whole</b> structure is marked as copy. That means that if some entries below the copy are missing, they are reported as removed from the copy on the next commit. <br/> (Of course it is possible to mark files as copied, too; non-recursive copies are not possible, but can be emulated by having parts of the destination tree removed.)<b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>TODO: There will be differences in the exact usage - copy<b> will try to run the cp</b> command, whereas copied<b> will just remember the relation.</b></p>
<p>If this command are used without parameters, the currently defined relations are printed; please keep in mind that the <b>key</b> is the destination name, ie. the 2nd line of each pair!<b></b><b></b><b></b></p>
<p> The input format for load<b> is newline-separated - first a SRC</b> line, followed by a DEST<b> line, then an line with just a dot ('.'</b>) as delimiter. If you've got filenames with newlines or other special characters, you have to give the paths as arguments.<b></b><b></b><b></b></p>
<p> Internally the paths are stored relative to the working copy base directory, and they're printed that way, too.<b></b><b></b><b></b></p>
<p> Later definitions are <b>appended</b> to the internal database; to undo mistakes, use the <b>uncopy</b> action.<b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p><b>Important:</b> User-defined properties like <b>fsvs:commit-pipe</b> are <b>not</b> copied to the destinations, because of space/time issues (traversing through entire subtrees, copying a lot of property-files) and because it's not sure that this is really wanted. <b>TODO:</b> option for copying properties?</p><p>As subversion currently treats a rename as copy+delete, the <b>mv</b> command is an alias to <b>cp</b>.</p> <p>If you have a need to give the filenames dump<b> or load</b> as first parameter for copyfrom relations, give some path, too, as in './dump'<b>.</b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>The source is internally stored as URL with revision number, so that operations like these</p>
<pre>   $ fsvs cp a b
   $ rm a/1
   $ fsvs ci a
   $ fsvs ci b
</pre>
<p> <br/> work - FSVS sends the old (too recent!) revision number as source, and so the local filelist stays consistent with the repository. <br/> But it is not implemented (yet) to give an URL as copyfrom source directly - we'd have to fetch a list of entries (and possibly the data!) from the repository.</p> <p><b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>copyfrom-detect</h2>

<pre> fsvs copyfrom-detect [paths...]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command tells FSVS to look through the new entries, and see whether it can find some that seem to be copied from others already known. <br/> It will output a list with source and destination path and why it could match.<b></b><b></b><b></b></p>
<p> This is just for information purposes and doesn't change any FSVS state, (TODO: unless some option/parameter is set).<b></b><b></b><b></b></p>
<p> The list format is <b>on purpose</b> incompatible with the load<b> syntax, as the best match normally has to be taken manually.</b><b></b><b></b></p>
<p> If <b>verbose</b> is used, an additional value giving the percentage of matching blocks, and the count of possibly copied entries is printed.<b></b><b></b><b></b></p>
<p> Example:</p>

<pre>   $ fsvs copyfrom-list -v
   newfile1
     md5:oldfileA
   newfile2
     md5:oldfileB
     md5:oldfileC
     md5:oldfileD
   newfile3
     inode:oldfileI
     manber=82.6:oldfileF
     manber=74.2:oldfileG
     manber=53.3:oldfileH
     ...
   3 copyfrom relations found.
</pre>
<p><b></b><b></b><b></b></p>
<p> The abbreviations are: <i>md5</i> The <b>MD5</b> of the new file is identical to that of one or more already committed files; there is no percentage.</p>
<p><i>inode</i> The <b>device/inode</b> number is identical to the given known entry; this could mean that the old entry has been renamed or hardlinked. <b>Note:</b> Not all filesystems have persistent inode numbers (eg. NFS) - so depending on your filesystems this might not be a good indicator!</p>
<p><i>name</i> The entry has the same name as another entry.</p>
<p><i>manber</i> Analysing files of similar size shows some percentage of (variable-sized) <b>common blocks</b> (ignoring the order of the blocks).</p>
<p><i>dirlist</i> The new directory has similar files to the old directory. <br/> The percentage is (number_of_common_entries)/(files_in_dir1 + files_in_dir2 - number_of_common_entries).</p>
<p><i></i><i></i><i></i></p>

<p><b>Note:</b></p>
<p><b>manber</b> matching is not implemented yet.</p><p>If too many possible matches for an entry are found, not all are printed; only an indicator ...<b> is shown at the end.</b></p> <p><b></b><b></b><b></b></p> <h2>uncp</h2>

<pre> fsvs uncopy DEST [DEST ...]
</pre>
<p><b></b><b></b><b></b></p>
<p> The uncopy<b> command removes a copyfrom</b> mark from the destination entry. This will make the entry unknown again, and reported as New<b> on the next invocations.</b><b></b><b></b></p>
<p> Only the base of a copy can be un-copied; if a directory structure was copied, and the given entry is just implicitly copied, this command will return an error.<b></b><b></b><b></b></p>
<p> This is not folded in <b>revert</b>, because it's not clear whether revert<b> on copied, changed entries should restore the original copyfrom data or remove the copy attribute; by using another command this is no longer ambiguous.</b><b></b><b></b></p>
<p> Example:</p>

<pre>   $ fsvs copy SourceFile DestFile
   # Whoops, was wrong!
   $ fsvs uncopy DestFile
</pre>
<p><b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>diff</h2>

<pre> fsvs diff [-v] [-r rev[:rev2]] [-R] PATH [PATH...]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command gives you diffs between local and repository files.<b></b><b></b><b></b></p>
<p> With -v<b> the meta-data is additionally printed, and changes shown.</b><b></b><b></b></p>
<p> If you don't give the revision arguments, you get a diff of the base revision in the repository (the last commit) against your current local file. With one revision, you diff this repository version against your local file. With both revisions given, the difference between these repository versions is calculated.<b></b><b></b><b></b></p>
<p> You'll need the diff<b> program, as the files are simply passed as parameters to it.</b><b></b><b></b></p>
<p> The default is to do non-recursive diffs; so fsvs diff .<b> will output the changes in all files </b><b>in the current directory</b><b> and below.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> The output for special files is the diff of the internal subversion storage, which includes the type of the special file, but no newline at the end of the line (which diff<b> complains about).</b><b></b><b></b></p>
<p> For entries marked as copy the diff against the (clean) source entry is printed.<b></b><b></b><b></b></p>
<p> Please see also <b>Options relating to the 'diff' action</b> and <b>Using colordiff</b>.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>export</h2>

<pre> fsvs export REPOS_URL [-r rev]
</pre>
<p><b></b><b></b><b></b></p>
<p> If you want to export a directory from your repository <b>without</b> storing any FSVS-related data you can use this command.<b></b><b></b><b></b></p>
<p> This restores all meta-data - owner, group, access mask and modification time; its primary use is for data recovery.<b></b><b></b><b></b></p>
<p> The data gets written (in the correct directory structure) below the current working directory; if entries already exist, the export will stop, so this should be an empty directory.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>help</h2>

<pre> help [command]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command shows general or specific <b>help</b> (for the given command). A similar function is available by using -h<b> or -</b>? after a command.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>groups</h2>
<p> <b></b><b></b><b></b></p>

<pre> fsvs groups dump|load
 fsvs groups [prepend|append|at=n] group-definition [group-def ...]
 fsvs ignore [prepend|append|at=n] pattern [pattern ...]
 fsvs groups test [-v|-q] [pattern ...]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command adds patterns to the end of the pattern list, or, with prepend<b>, puts them at the beginning of the list. With at=x</b> the patterns are inserted at the position x<b> , counting from 0.</b><b></b><b></b></p>
<p> The difference between groups<b> and ignore</b> is that groups<b> </b><b>requires</b><b> a group name, whereas the latter just assumes the default group ignore</b><b>.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> For the specification please see the related <b>documentation</b> .<b></b><b></b><b></b></p>
<p> fsvs dump<b> prints the patterns to STDOUT</b> . If there are special characters like CR<b> or LF</b> embedded in the pattern <b>without encoding</b> (like \r<b> or \n</b>), the output will be garbled.<b></b><b></b><b></b></p>
<p> The patterns may include *<b> and </b>? as wildcards in one directory level, or **<b> for arbitrary strings.</b><b></b><b></b></p>
<p> These patterns are only matched against new (not yet known) files; entries that are already versioned are not invalidated. <br/> If the given path matches a new directory, entries below aren't found, either; but if this directory or entries below are already versioned, the pattern doesn't work, as the match is restricted to the directory.<b></b><b></b><b></b></p>
<p> So:</p>

<pre>     fsvs ignore ./tmp
</pre>
<p> <br/> ignores the directory tmp<b>; but if it has already been committed, existing entries would have to be unmarked with </b><b>fsvs unversion</b><b>. Normally it's better to use</b></p>

<pre>     fsvs ignore ./tmp/**
</pre>
<p> <br/> as that takes the directory itself (which might be needed after restore as a mount point anyway), but ignore <b>all</b> entries below. <br/> Currently this has the drawback that mtime changes will be reported and committed; this is not the case if the whole directory is ignored.<b></b><b></b><b></b></p>
<p> Examples:</p>

<pre>     fsvs group group:unreadable,mode:4:0
     fsvs group 'group:secrets,/etc/*shadow'
     fsvs ignore /proc
     fsvs ignore /dev/pts
     fsvs ignore './var/log/*-*'
     fsvs ignore './**~'
     fsvs ignore './**/*.bak'
     fsvs ignore prepend 'take,./**.txt'
     fsvs ignore append 'take,./**.svg'
     fsvs ignore at=1 './**.tmp'
     fsvs group dump
     fsvs group dump -v
     echo './**.doc' | fsvs ignore load
     # Replaces the whole list
</pre>
<p><b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>Please take care that your wildcard patterns are not expanded by the shell!</p>
<p><b></b><b></b><b></b></p> <h3>Testing patterns</h3>
<p> To see more easily what different patterns do you can use the test<b> subcommand. The following combinations are available:</b></p>

<ul> <li>fsvs groups test <i>pattern</i><i> Tests </i><b>only</b><i> the given pattern against all new entries in your working copy, and prints the matching paths. The pattern is not stored in the pattern list.</i></li> <li>fsvs groups test<i></i> <br/> <i> Uses the already defined patterns on the new entries, and prints the group name, a tab, and the path.</i> <br/> <i> With -v</i> you can see the matching pattern in the middle column, too.</li>
</ul>
<p><i></i><i></i><i></i></p>
<p> By using -q<i> you can avoid getting the whole list; this makes sense if you use the </i><b>group_stats</b><i> option at the same time.</i><b></b><i></i><b></b><i></i><b></b></p>
<p><b></b><b></b><b></b></p> <h2>rign</h2>

<pre> fsvs rel-ignore [prepend|append|at=n] path-spec [path-spec ...]
 fsvs ri [prepend|append|at=n] path-spec [path-spec ...]
</pre>
<p><b></b><b></b><b></b></p>
<p> If you keep the same repository data at more than one working copy on the same machine, it will be stored in different paths - and that makes absolute ignore patterns infeasible. But relative ignore patterns are anchored at the beginning of the WC root - which is a bit tiring to type if you're deep in your WC hierarchy and want to ignore some files.<b></b><b></b><b></b></p>
<p> To make that easier you can use the rel-ignore<b> (abbreviated as ri</b>) command; this converts all given path-specifications (which may include wildcards as per the shell pattern specification above) to WC-relative values before storing them.<b></b><b></b><b></b></p>
<p> Example for /etc<b> as working copy root:</b></p>

<pre>        fsvs rel-ignore '/etc/X11/xorg.conf.*'
 
        cd /etc/X11
        fsvs rel-ignore 'xorg.conf.*'
</pre>
<p> <br/> Both commands would store the pattern './X11/xorg.conf.*'.<b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>This works only for <b>shell patterns</b>.</p>
<p>For more details about ignoring files please see the <b>ignore</b> command and <b>Specification of groups and patterns</b>.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>info</h2>

<pre> fsvs info [-R [-R]] [PATH...]
</pre>
<p><b></b><b></b><b></b></p>
<p> Use this command to show information regarding one or more entries in your working copy. <br/> You can use -v<b> to obtain slightly more information.</b><b></b><b></b></p>
<p> This may sometimes be helpful for locating bugs, or to obtain the URL and revision a working copy is currently at.<b></b><b></b><b></b></p>
<p> Example:</p>

<pre>     $ fsvs info
     URL: file:
     ....       200  .
             Type:           directory
             Status:         0x0
             Flags:          0x100000
             Dev:            0
             Inode:          24521
             Mode:           040755
             UID/GID:        1000/1000
             MTime:          Thu Aug 17 16:34:24 2006
             CTime:          Thu Aug 17 16:34:24 2006
             Revision:       4
             Size:           200
</pre>
<p><b></b><b></b><b></b></p>
<p> The default is to print information about the given entry only. With a single -R<b> you'll get this data about </b><b>all</b><b> entries of a given directory; with another -R</b><b> you'll get the whole (sub-)tree.</b><b></b><b></b><b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>log</h2>

<pre> fsvs log [-v] [-r rev1[:rev2]] [-u name] [path]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command views the revision log information associated with the given <i>path</i> at its topmost URL, or, if none is given, the highest priority URL.<i></i><i></i><i></i></p>
<p> The optional <i>rev1</i> and <i>rev2</i> can be used to restrict the revisions that are shown; if no values are given, the logs are given starting from HEAD<i> downwards, and then a limit on the number of revisions is applied (but see the </i><b>limit</b><i> option).</i><b></b><i></i><b></b><i></i><b></b></p>
<p> If you use the <b>-v</b> -option, you get the files changed in each revision printed, too.<b></b><b></b><b></b></p>
<p> There is an option controlling the output format; see the <b>log_output option</b>.<b></b><b></b><b></b></p>
<p> Optionally the name of an URL can be given after -u<b>; then the log of this URL, instead of the topmost one, is shown.</b><b></b><b></b></p>
<p> TODOs:</p>
<ul> <li>--stop-on-copy<b></b></li> <li>Show revision for <b>all</b> URLs associated with a working copy? In which order?</li>
</ul>
<p><b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>prop-get</h2>

<pre> fsvs prop-get PROPERTY-NAME PATH...
</pre>
<p><b></b><b></b><b></b></p>
<p> Prints the data of the given property to STDOUT<b>.</b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>Be careful! This command will dump the property <b>as it is</b>, ie. with any special characters! If there are escape sequences or binary data in the property, your terminal might get messed up!
<br/> If you want a safe way to look at the properties, use prop-list with the -v<b> parameter.</b></p>
<p><b></b><b></b><b></b></p> <h2>prop-set</h2>

<pre> fsvs prop-set [-u URLNAME] PROPERTY-NAME VALUE PATH...
</pre>
<p><b></b><b></b><b></b></p>
<p> This command sets an arbitrary property value for the given path(s).<b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>Some property prefixes are reserved; currently everything starting with svn:<b> throws a (fatal) warning, and fsvs:</b> is already used, too. See <b>Special property names</b>.</p>
<p>If you're using a multi-URL setup, and the entry you'd like to work on should be pinned to a specific URL, you can use the -u<b> parameter; this is like the </b><b>add</b><b> command, see there for more details.</b><b></b><b></b><b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>prop-del</h2>

<pre> fsvs prop-del PROPERTY-NAME PATH...
</pre>
<p><b></b><b></b><b></b></p>
<p> This command removes a property for the given path(s).<b></b><b></b><b></b></p>
<p> See also <b>prop-set</b>.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>prop-list</h2>

<pre> fsvs prop-list [-v] PATH...
</pre>
<p><b></b><b></b><b></b></p>
<p> Lists the names of all properties for the given entry. <br/> With -v<b>, the value is printed as well; special characters will be translated, as arbitrary binary sequences could interfere with your terminal settings.</b><b></b><b></b></p>
<p> If you need raw output, post a patch for --raw<b>, or write a loop with </b><b>prop-get</b><b>.</b><b></b><b></b><b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>remote-status</h2>

<pre> fsvs remote-status PATH [-r rev]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command looks into the repository and tells you which files would get changed on an <b>update</b> - it's a dry-run for <b>update</b> .<b></b><b></b><b></b></p>
<p> Per default it compares to HEAD<b>, but you can choose another revision with the -r</b> parameter.<b></b><b></b><b></b></p>
<p> Please see the <b>update</b> documentation for details regarding multi-URL usage.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>resolve</h2>

<pre> fsvs resolve PATH [PATH...]
</pre>
<p><b></b><b></b><b></b></p>
<p> When FSVS tries to update local files which have been changed, a conflict might occur. (For various ways of handling these please see the <b>conflict</b> option.)<b></b><b></b><b></b></p>
<p> This command lets you mark such conflicts as resolved.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>revert</h2>

<pre> fsvs revert [-rRev] [-R] PATH [PATH...]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command undoes local modifications:</p>
<ul> <li>An entry that is marked to be unversioned gets this flag removed.</li> <li>For a already versioned entry (existing in the repository) the local entry is replaced with its repository version, and its status and flags are cleared.</li> <li>An entry that is a <b>modified</b> copy destination gets reverted to the copy source data.</li> <li>Manually added entries are changed back to <i>'N'</i>ew.<b></b></li>
</ul>
<p><b></b><b></b><b></b></p>
<p> Please note that implicitly copied entries, ie. entries that are marked as copied because some parent directory is the base of a copy, <b>can not</b> be un-copied; they can only be reverted to their original (copied-from) data, or removed.<b></b><b></b><b></b></p>
<p> If you want to undo a copy<b> operation, please see the </b><b>uncopy</b><b> command.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> See also <b>HOWTO: Understand the entries' statii</b>.<b></b><b></b><b></b></p>
<p> If a directory is given on the command line <b>all versioned entries in this directory</b> are reverted to the old state; this behaviour can be modified with <b>-R/-N</b>, or see below.<b></b><b></b><b></b></p>
<p> The reverted entries are printed, along with the status they had <b>before</b> the revert (because the new status is per definition <i>unchanged</i>).<i></i><i></i><i></i></p>
<p> If a revision is given, the entries' data is taken from this revision; furthermore, the <b>new</b> status of that entry is shown.<b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>Please note that mixed revision working copies are not (yet) possible; the <i>BASE</i> revision is not changed, and a simple revert<i> without a revision arguments gives you that.</i>
<br/>
<i> By giving a revision parameter you can just choose to get the text from a different revision.</i></p>
<p><i></i><i></i><i></i></p> <h3>Difference to update</h3>
<p> If something doesn't work as it should in the installation you can revert entries until you are satisfied, and directly <b>commit</b> the new state.<b></b><b></b><b></b></p>
<p> In contrast, if you <b>update</b> to an older version, you</p>
<ul> <li>cannot choose single entries (no mixed revision working copies yet),</li> <li>and you cannot commit the old version with changes, as the 'skipped' (later) changes will create conflicts in the repository.</li>
</ul>
<p><b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>Currently only known entries are handled.</h3>
<p> If you need a switch (like --delete<b> in <a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> ) to remove unknown (new, not yet versioned) entries, to get the directory in the exact state it is in the repository, please tell the dev@<b> mailing list.</b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>Removed directory structures</h3>
<p> If a path is specified whose parent is missing, fsvs<b> complains.</b> <br/> <b> We plan to provide a switch (probably -p</b>), which would create (a sparse) tree up to this entry.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>Recursive behaviour</h3>
<p> When the user specifies a non-directory entry (file, device, symlink), this entry is reverted to the old state.<b></b><b></b><b></b></p>
<p> If the user specifies a directory entry, these definitions should apply: command line switchresult -N<b> this directory only (meta-data), none this directory, and direct children of the directory, -R</b> this directory, and the complete tree below. <b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>Working with copied entries</h3>
<p> If an entry is marked as copied from another entry (and not committed!), a revert<b> will fetch the original copyfrom source. To undo the copy setting use the </b><b>uncopy</b><b> command.</b><b></b><b></b><b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>status</h2>

<pre> fsvs status [-C [-C]] [-v] [-f filter] [PATHs...]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command shows the entries that have been changed locally since the last commit.<b></b><b></b><b></b></p>
<p> The most important output formats are:</p>
<ul> <li>A status columns of four (or, with -v<b> , six) characters. There are either flags or a '.' printed, so that it's easily parsed by scripts -- the number of columns is only changed by </b><b>-q, -v -- verbose/quiet</b><b>.</b></li> <li>The size of the entry, in bytes, or 'dir'<b> for a directory, or 'dev'</b> for a device.</li> <li>The path and name of the entry, formatted by the <b>path</b> option.</li>
</ul>
<p><b></b><b></b><b></b></p>
<p> Normally only changed entries are printed; with -v<b> all are printed, but see the </b><b>filter</b><b> option for more details.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> The status column can show the following flags:</p>
<ul> <li> 'D'<b> and 'N'</b> are used for <i>deleted</i> and <i>new</i> entries.</li> <li> 'd'<i> and 'n'</i> are used for entries which are to be unversioned or added on the next commit; the characters were chosen as <i>little delete</i> (only in the repository, not removed locally) and <i>little new</i> (although <b>ignored</b>). See <b>add</b> and <b>unversion</b>. <br/> If such an entry does not exist, it is marked with an '!'<b> in the last column -- because it has been manually marked, and so the removal is unexpected.</b></li> <li>A changed type (character device to symlink, file to directory etc.) is given as 'R'<b> (replaced), ie. as removed and newly added.</b></li> <li> <br/> If the entry has been modified, the change is shown as 'C'<b>.</b> <br/> <b> If the modification or status change timestamps (mtime, ctime) are changed, but the size is still the same, the entry is marked as possibly changed (a question mark '</b>?' in the last column) - but see <b>change detection</b> for details.</li> <li>A 'x'<b> signifies a conflict.</b></li> <li> <br/> The meta-data flag 'm'<b> shows meta-data changes like properties, modification timestamp and/or the rights (owner, group, mode); depending on the </b><b>-v/-q</b><b> command line parameters, it may be split into 'P'</b><b> (properties), 't'</b><b> (time) and 'p'</b><b> (permissions).</b> <br/> <b> If 'P'</b><b> is shown for the non-verbose case, it means </b><b>only</b><b> property changes, ie. the entries filesystem meta-data is unchanged.</b></li> <li>A '+'<b> is printed for files with a copy-from history; to see the URL of the copyfrom source, see the </b><b>verbose</b><b> option.</b></li>
</ul>
<p><b></b><b></b><b></b></p>
<p> Here's a table with the characters and their positions:</p>

<pre> *   Without -v    With -v
 *     ....         ......
 *     NmC?         NtpPC?
 *     DPx!         D   x!
 *     R  +         R    +
 *     d            d
 *     n            n
 * </pre>
<p><b></b><b></b><b></b></p>
<p> Furthermore please take a look at the <b>stat_color</b> option, and for more information about displayed data the <b>verbose</b> option.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>sync-repos</h2>

<pre> fsvs sync-repos [-r rev] [working copy base]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command loads the file list afresh from the repository. <br/> A following commit will send all differences and make the repository data identical to the local.<b></b><b></b><b></b></p>
<p> This is normally not needed; the only use cases are</p>
<ul> <li>debugging and</li> <li>recovering from data loss in the <b>$FSVS_WAA</b> area.</li>
</ul>
<p><b></b><b></b><b></b></p>
<p> It might be of use if you want to backup two similar machines. Then you could commit one machine into a subdirectory of your repository, make a copy of that directory for another machine, and sync<b> this other directory on the other machine.</b><b></b><b></b></p>
<p> A commit then will transfer only _changed_ files; so if the two machines share 2GB of binaries (/usr<b> , /bin</b> , /lib<b> , ...) then these 2GB are still shared in the repository, although over time they will deviate (as both committing machines know nothing of the other path with identical files).</b><b></b><b></b></p>
<p> This kind of backup could be substituted by two or more levels of repository paths, which get <i>overlaid</i> in a defined priority. So the base directory, which all machines derive from, will be committed from one machine, and it's no longer necessary for all machines to send identical files into the repository.<i></i><i></i><i></i></p>
<p> The revision argument should only ever be used for debugging; if you fetch a filelist for a revision, and then commit against later revisions, problems are bound to occur.<i></i><i></i><i></i></p>

<p><b>Note:</b></p>
<p>There's issue 2286 in subversion which describes sharing identical files in the repository in unrelated paths. By using this relaxes the storage needs; but the network transfers would still be much larger than with the overlaid paths.</p>
<p><b></b><b></b><b></b></p> <h2>update</h2>

<pre> fsvs update [-r rev] [working copy base]
 fsvs update [-u url@rev ...] [working copy base]
</pre>
<p><b></b><b></b><b></b></p>
<p> This command does an update on the current working copy; per default for all defined URLs, but you can restrict that via <b>-u</b>.<b></b><b></b><b></b></p>
<p> It first reads all filelist changes from the repositories, overlays them (so that only the highest-priority entries are used), and then fetches all necessary changes.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>Updating to zero</h3>
<p> If you start an update with a target revision of zero, the entries belonging to that URL will be removed from your working copy, and the URL deleted from your URL list. <br/> This is a convenient way to replace an URL with another. <br/> <b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>As FSVS has no full mixed revision support yet, it doesn't know whether under the removed entry is a lower-priority one with the same path, which should get visible now.
<br/> Directories get changed to the highest priority URL that has an entry below (which might be hidden!).</p>
<p>Because of this you're advised to either use that only for completely distinct working copies, or do a <b>sync-repos</b> (and possibly one or more <b>revert</b> calls) after the update.<b></b><b></b><b></b></p>
<p><b></b><b></b><b></b></p> <h2>urls</h2>

<pre> fsvs urls URL [URLs...]
 fsvs urls dump
 fsvs urls load
</pre>
<p><b></b><b></b><b></b></p>
<p> Initializes a working copy administrative area and connects the<b> current working directory to REPOS_URL</b>. All commits and updates will be done to this directory and against the given URL.<b></b><b></b><b></b></p>
<p> Example:</p>

<pre> fsvs urls http://svn/repos/installation/machine-1/trunk
</pre>
<p><b></b><b></b><b></b></p>
<p> For a format definition of the URLs please see the chapter <b>Format of URLs</b>.<b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>If there are already URLs defined, and you use that command later again, please note that as of 1.0.18 <b>the older URLs are not overwritten</b> as before, but that the new URLs are <b>appended</b> to the given list! If you want to start afresh, use something like</p>
<pre> true | fsvs urls load
</pre> <p><b></b><b></b><b></b></p> <h3>Loading URLs</h3>
<p> You can load a list of URLs from STDIN<b>; use the load</b> subcommand for that.<b></b><b></b><b></b></p>
<p> Example:</p>

<pre> ( echo 'N:local,prio:10,http://svn/repos/install/machine-1/trunk' ;
     echo 'P:50,name:common,http://svn/repos/install/common/trunk' ) |
   fsvs urls load
</pre>
<p><b></b><b></b><b></b></p>
<p> Empty lines are ignored.<b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>Dumping the defined URLs</h3>
<p> To see which URLs are in use for the current WC, you can use dump<b>.</b><b></b><b></b></p>
<p> As an optional parameter you can give a format statement: p<b> priority n</b> name r<b> current revision t</b> target revision R<b> readonly-flag u</b> URL I<b> internal number for this URL </b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>That's not a real printf()-format<b>; only these and a few \</b> sequences are recognized.</p>
<p>Example:</p>

<pre> fsvs urls dump '  %u %n:%p\n'
   http://svn/repos/installation/machine-1/trunk local:10
   http://svn/repos/installation/common/trunk common:50
</pre>
<p><b></b><b></b><b></b></p>
<p> The default format is 'name:%n,prio:%p,target:%t,ro:%r,%u\\n'<b>; for a more readable version you can use </b><b>-v</b><b>.</b><b></b><b></b><b></b><b></b><b></b></p>
<p> <b></b><b></b><b></b></p> <h3>Loading URLs</h3>
<p> You can change the various parameters of the defined URLs like this:</p>

<pre> # Define an URL
 fsvs urls name:url1,target:77,readonly:1,http://anything/...
 # Change values
 fsvs urls name:url1,target:HEAD
 fsvs urls readonly:0,http://anything/...
 fsvs urls name:url1,prio:88,target:32
</pre>
<p><b></b><b></b><b></b></p>

<p><b>Note:</b></p>
<p>FSVS as yet doesn't store the whole tree structures of all URLs. So if you change the priority of an URL, and re-mix the directory trees that way, you'll need a <b>sync-repos</b> and some <b>revert</b> commands. I'd suggest to avoid this, until FSVS does handle that case better.</p>
<p><b></b><b></b><b></b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for fsvs from the source code.</p>
