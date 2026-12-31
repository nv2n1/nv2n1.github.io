---
title: "fsvs-options(5)"
name: "fsvs-options"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fsvs-options/"
description: "Further options for FSVS. – FSVS understands some other options, that modify its behaviour."
---

<p>Further options for FSVS. –</p>
<p>List of settings that modify FSVS' behaviour. List of settings that modify FSVS' behaviour.</p>
<p>FSVS understands some options that modify its behaviour in various small ways.</p> <h2>Overview</h2> <h3>This document</h3>
<p>This document lists all available options in FSVS, in an <b>full listing</b> and in <b>groups</b>.</p>
<p>Furthermore you can see their <b>relative priorities</b> and some <b>examples</b>.</p> <h3>Semantic groups</h3>
<ul> <li><b>Output settings and entry filtering</b></li> <li><b>Diffing and merging on update</b></li> <li><b>Options for commit</b></li> <li><b>Performance and tuning related options</b></li> <li><b>Base configuration</b></li> <li><b>Debugging and diagnosing</b></li>
</ul> <h3>Sorted list of options</h3>
<p>FSVS currently knows:</p>

<ul> <li>all_removed<b> - </b><b>Trimming the list of deleted entries</b><b></b></li> <li>author<b> - </b><b>Author</b><b></b></li> <li>change_check<b> - </b><b>Change detection</b><b></b></li> <li>colordiff<b> - </b><b>Using colordiff</b><b></b></li> <li>commit_to<b> - </b><b>Destination URL for commit</b><b></b></li> <li>conflict<b> - </b><b>How to resolve conflicts on update</b><b></b></li> <li>conf<b> - </b><b>Path definitions for the config and WAA area</b><b>.</b></li> <li>config_dir<b> - </b><b>Configuration directory for the subversion libraries</b><b>.</b></li> <li>copyfrom_exp<b> - </b><b>Avoiding expensive compares on </b><b>copyfrom-detect</b><b></b><b></b></li> <li>debug_output<b> - </b><b>Destination for debug output</b><b></b></li> <li>debug_buffer<b> - </b><b>Using a debug buffer</b><b></b></li> <li>delay<b> - </b><b>Waiting for a time change after working copy operations</b><b></b></li> <li>diff_prg<b>, diff_opt</b>, diff_extra<b> - </b><b>Options relating to the 'diff' action</b><b></b></li> <li>dir_exclude_mtime<b> - </b><b>Ignore mtime-metadata changes for directories</b><b></b></li> <li>dir_sort<b> - </b><b>Directory sorting</b><b></b></li> <li>empty_commit<b> - </b><b>Doing empty commits</b><b></b></li> <li>empty_message<b> - </b><b>Avoid commits without a commit message</b><b></b></li> <li>filter<b> - </b><b>Filtering entries</b><b>, but see </b><b>-f</b><b>.</b></li> <li>group_stats<b> - </b><b>Getting grouping/ignore statistics</b><b>.</b></li> <li>limit<b> - </b><b>'fsvs log' revision limit</b><b></b></li> <li>log_output<b> - </b><b>'fsvs log' output format</b><b></b></li> <li>merge_prg<b>, merge_opt</b> - <b>Options regarding the 'merge' program</b></li> <li>mkdir_base<b> - </b><b>Creating directories in the repository above the URL</b><b></b></li> <li>path<b> - </b><b>Displaying paths</b><b></b></li> <li>softroot<b> - </b><b>Using an alternate root directory</b><b></b></li> <li>stat_color<b> - </b><b>Status output coloring</b><b></b></li> <li>stop_change<b> - </b><b>Checking for changes in a script</b><b></b></li> <li>verbose<b> - </b><b>Verbosity flags</b><b></b></li> <li>warning<b> - </b><b>Setting warning behaviour</b><b>, but see </b><b>-W</b><b>.</b></li> <li>waa<b> - </b><b>waa</b><b>.</b></li>
</ul> <h3>Priorities for option setting</h3>
<p>The priorities are</p>

<ul> <li>Command line <i></i>(highest)</li> <li>Environment variables. These are named as FSVS_<i></i><i>{upper-case option name}</i><i>.</i></li> <li>$HOME/.fsvs/wc-dir/config<i></i></li> <li>$FSVS_CONF/wc-dir/config<i></i></li> <li>$HOME/.fsvs/config<i></i></li> <li>$FSVS_CONF/config<i></i></li> <li>Default value, compiled in <i></i>(lowest)</li>
</ul>
<p><b>Note:</b></p>
<p>The $HOME-dependent<b> configuration files are not implemented currently. Volunteers?</b></p>
<p>Furthermore there are 'intelligent' run-time dependent settings, like turning off colour output when the output is redirected. Their priority is just below the command line - so they can always be overridden if necessary.</p> <h3>Examples</h3>
<p>Using the commandline:</p>

<pre>     fsvs -o path=environment
     fsvs -opath=environment
</pre>
<p> <br/> Using environment variables:</p>

<pre>     FSVS_PATH=absolute fsvs st
</pre>
<p> <br/> A configuration file, from $FSVS_CONF/config<b> or in a WC-specific path below $FSVS_CONF</b>:</p>

<pre>     # FSVS configuration file
     path=wcroot
</pre> <h2>Output settings and entry filtering</h2> <h3>Trimming the list of deleted entries</h3>
<p>If you remove a directory, all entries below are implicitly known to be deleted, too. To make the <b>status</b> output shorter there's the all_removed<b> option which, if set to no</b>, will cause children of removed entries to be omitted.</p>
<p>Example for the config file:</p>

<pre>    all_removed=no
</pre> <h3>Ignore mtime-metadata changes for directories</h3>
<p>When this option is enabled, directories where only the mtime changed are not reported on <b>status</b> anymore.</p>
<p>This is useful in situations where temporary files are created in directories, eg. by text editors. (Example: VIM<b> swapfiles when no directory</b> option is configured).</p>
<p>Example for the config file:</p>

<pre>    dir_exclude_mtime=yes
</pre> <h3>Directory sorting</h3>
<p>If you'd like to have the output of <b>status</b> sorted, you can use the option dir_sort=yes<b>. FSVS will do a run through the tree, to read the status of the entries, and then go through it again, but sorted by name.</b></p>
<p><b>Note:</b></p>
<p>If FSVS aborts with an error during <b>status</b> output, you might want to turn this option off again, to see where FSVS stops; the easiest way is on the command line with -odir_sort=no<b>.</b></p> <h3>Filtering entries</h3>
<p>Please see the command line parameter for <b>-f</b>, which is identical.</p>

<pre>    fsvs -o filter=mtime</pre> <h3>'fsvs log' revision limit</h3>
<p>There are some defaults for the number of revisions that are shown on a 'fsvs log'<b> command:</b></p>

<ul> <li>2 revisions given (-rX:Y<b>): abs</b>(X-Y)+1, ie. all revisions in that range.</li> <li>1 revision given: exactly that one.</li> <li>no revisions given: from HEAD<b> to 1, with a maximum of 100.</b></li>
</ul>
<p>As this option can only be used to set an upper limit of revisions, it makes most sense for the no-revision-arguments case.</p> <h3>'fsvs log' output format</h3>
<p>You can modify aspects of the <b>fsvs log</b> output format by setting the log_output<b> option to a combination of these flags:</b></p>

<dl> 
<dt>•</dt> 
<dd>color:<b> This uses color in the output, similar to cg-log</b> (cogito-log<b>); the header and separator lines are highlighted.</b></dd>
</dl>
<p><b>Note:</b></p>
<p>This uses ANSI escape sequences, and tries to restore the default color; if you know how to do that better (and more compatible), please tell the developer mailing list.</p>
<dl> 
<dt>•</dt> 
<dd>indent:<b> Additionally you can shift the log message itself a space to the right, to make the borders clearer.</b></dd>
</dl>
<p>Furthermore the value normal<b> is available; this turns off all special handling.</b></p>
<p><b>Note:</b></p>
<p>If you start such an option, the value is reset; so if you specify log_output=color<b>,indent in the global config file, and use log_output=color</b> on the commandline, only colors are used. This is different to the <b>Filtering entries</b> option, which is cumulating.</p> <h3>Displaying paths</h3>
<p>You can specify how paths printed by FSVS should look like; this is used for the entry status output of the various actions, and for the diff header lines.</p>
<p>There are several possible settings, of which one can be chosen via the path<b> option.</b></p>

<ul> <li> <br/> wcroot<b></b> <br/> <b> This is the old, traditional FSVS setting, where all paths are printed relative to the working copy root.</b></li> <li> <br/> parameter<b></b> <br/> <b> With this setting FSVS works like most other programs - it uses the first best-matching parameter given by the user, and appends the rest of the path.</b> <br/> <b> This is the new default.</b></li>
</ul>
<p><b>Note:</b></p>
<p>Internally FSVS still first parses all arguments, and then does a single run through the entries. So if some entry matches more than one parameter, it is printed using the first match.</p>
<dl> 
<dt>•</dt> 
<dd>absolute<b></b> <br/> <b> All paths are printed in absolute form. This is useful if you want to paste them into other consoles without worrying whether the current directory matches, or for using them in pipelines.</b></dd>
</dl>
<p>The next two are nearly identical to absolute<b>, but the beginning of paths are substituted by environment variables. This makes sense if you want the advantage of full paths, but have some of them abbreviated.</b></p>

<ul> <li> <br/> environment<b></b> <br/> <b> Match variables to directories after reading the known entries, and use this cached information. This is faster, but might miss the best case if new entries are found (which would not be checked against possible longer hits).</b> <br/> <b> Furthermore, as this works via associating environment variables to entries, the environment variables must at least match the working copy base - shorter paths won't be substituted.</b></li> <li>full-environment<b></b> <br/> <b> Check for matches just before printing the path.</b> <br/> <b> This is slower, but finds the best fit.</b></li>
</ul>
<p><b>Note:</b></p>
<p>The string of the environment variables must match a directory name; the filename is always printed literally, and partial string matches are not allowed. Feedback wanted.</p><p>Only environment variables whose names start with WC<b> are used for substitution, to avoid using variables like $PWD</b>, $OLDPWD<b>, $HOME</b> and similar which might differ between sessions. Maybe the allowed prefixes for the environment variables should be settable in the configuration. Opinions to the users mailing list, please.</p> <p>Example, with /<b> as working copy base:</b></p>

<pre>$ cd /etc
$ fsvs -o path=wcroot st
$ fsvs -o path=absolute st
$ fsvs -o path=parameters st
$ fsvs -o path=parameters st .
$ fsvs -o path=parameters st /
$ fsvs -o path=parameters st X11
$ fsvs -o path=parameters st ../dev/..
$ fsvs -o path=parameters st X11 ../etc
$ fsvs -o path=parameters st ../etc X11
$ fsvs -o path=environ st
$ WCBAR=/etc fsvs -o path=wcroot st
$ WCBAR=/etc fsvs -o path=wcroot st /
$ WCBAR=/e fsvs -o path=wcroot st
$ WCBAR=/etc WCFOO=/etc/X11 fsvs -o path=wcroot st
$ touch /etc/X11/xinit/xinitrc
$ fsvs -o path=parameters st
$ fsvs -o path=parameters st X11 /etc/X11/xinit
</pre>
<p><b>Note:</b></p>
<p>At least for the command line options the strings can be abbreviated, as long as they're still identifiable. Please use the full strings in the configuration file, to avoid having problems in future versions when more options are available.</p> <h3>Status output coloring</h3>
<p>FSVS can colorize the output of the status lines; removed entries will be printed in red, new ones in green, and otherwise changed in blue. Unchanged (for -v<b>) will be given in the default color.</b></p>
<p>For this you can set stat_color=yes<b>; this is turned off</b> per default.</p>
<p>As with the other colorizing options this gets turned off<b> automatically if the output is not on a tty; on the command line you can override this, though.</b></p> <h3>Checking for changes in a script</h3>
<p>If you want to use FSVS in scripts, you might simply want to know whether anything was changed.</p>
<p>In this case use the stop_on_change<b> option, possibly combined with </b><b>Filtering entries</b><b>; this gives you no output on STDOUT</b><b>, but an error code on the first change seen:</b></p>

<pre>    fsvs -o stop_change=yes st /etc
        if fsvs status -o stop_change=yes -o filter=text /etc/init.d
        then
            echo No change found ...
        else
            echo Changes seen.
        fi
</pre> <h3>Verbosity flags</h3>
<p>If you want a bit more control about the data you're getting you can use some specific flags for the verbose<b> options.</b></p>

<ul> <li>none<b>,veryquiet - reset the bitmask, don't display anything.</b></li> <li>quiet<b> - only a few output lines.</b></li> <li>changes<b> - the characters showing what has changed for an entry.</b></li> <li>size<b> - the size for files, or the textual description (like 'dir'</b>).</li> <li>path<b> - the path of the file, formatted according to </b><b>the path option</b><b>.</b></li> <li>default<b> - The default value, ie. changes</b>, size<b> and name</b>.</li> <li>meta<b> - One more than the default so it can be used via a single '-v'</b>, it marks that the mtime and owner/group changes get reported as two characters.If '-v'<b> is used to achieve that, even entries without changes are reported, unless overridden by </b><b>Filtering entries</b><b>.</b></li> <li>url<b> - Displays the entries' top priority URL</b></li> <li>copyfrom<b> - Displays the URL this entry has been copied from (see </b><b>copy</b><b>).</b></li> <li>group<b> - The group this entry belongs to, see </b><b>group</b><b></b></li> <li>urls<b> - Displays all known URLs of this entry</b></li> <li>stacktrace<b> - Print the full stacktrace when reporting errors; useful for debugging.</b></li> <li>all<b> - Sets all flags. Mostly useful for debugging.</b></li>
</ul>
<p>Please note that if you want to display <b>fewer</b> items than per default, you'll have to clear the bitmask first, like this:</p>

<pre>    fsvs status -o verbose=none,changes,path
</pre> <h2>Diffing and merging on update</h2> <h3>Options relating to the 'diff' action</h3>
<p>The diff is not done internally in FSVS, but some other program is called, to get the highest flexibility.</p>
<p>There are several option values:</p>

<ul> <li>diff_prg<b>: The executable name, default 'diff'</b>.</li> <li>diff_opt<b>: The default options, default '-pu'</b>.</li> <li>diff_extra<b>: Extra options, no default.</b></li>
</ul>
<p>The call is done as</p>

<pre>    $diff_prg $diff_opt $file1 --label '$label1' $file2 --label '$label2' $diff_extra
</pre>
<p><b>Note:</b></p>
<p>In diff_opt<b> you should use only use command line flags without parameters; in diff_extra</b> you can encode a single flag with parameter (like '-U5'<b>). If you need more flexibility, write a shell script and pass its name as diff_prg</b>.</p>
<p>Advanced users might be interested in <b>exported environment variables</b>, too; with their help you can eg. start different diff<b> programs depending on the filename.</b></p> <h3>Using colordiff</h3>
<p>If you have colordiff<b> installed on your system, you might be interested in the colordiff</b> option.</p>
<p>It can take one of these values:</p>

<ul> <li>no<b>, off</b> or false:<b> Don't use colordiff</b>.</li> <li>empty (default value): Try to use colordiff<b> as executable, but don't throw an error if it can't be started; just pipe the data as-is to STDOUT</b>. (<i>Auto</i> mode.)</li> <li>anything else: Pipe the output of the diff<i> program (see </i><b>Options relating to the 'diff' action</b><i>) to the given executable.</i></li>
</ul>
<p>Please note that if STDOUT<i> is not a tty (eg. is redirected into a file), this option must be given on the command line to take effect.</i></p> <h3>How to resolve conflicts on update</h3>
<p>If you start an update, but one of the entries that was changed in the repository is changed locally too, you get a conflict.</p>
<p>There are some ways to resolve a conflict:</p>

<ul> <li>local<i> - Just take the local entry, ignore the repository.</i></li> <li>remote<i> - Overwrite any local change with the remote version.</i></li> <li>both<i> - Keep the local modifications in the file renamed to </i><i>filename</i><i>.mine</i><i>, and save the repository version as </i><i>filename</i><i>.r</i><i>XXX</i><i></i><i>, ie. put the revision number after the filename.</i></li>
</ul>
<p>The conflict must be solved manually, and the solution made known to FSVS via the <b>resolve</b> command.</p>
<p><b>Note:</b></p>
<p>As there's no known <i>good</i> version after this renaming, a zero byte file gets created.
<br/> Any <b>resolve</b> or <b>revert</b> command would make that current, and the changes that are kept in <i>filename</i>.mine<i> would be lost!</i>
<br/>
<i> You should only </i><b>revert</b><i> to the last repository version, ie. the data of </i><i>filename</i><i>.r</i><i>XXX</i><i></i><i>.</i></p>
<dl> 
<dt>•</dt> 
<dd>merge<i> - Call the program merge</i> with the common ancestor, the local and the remote version.</dd>
</dl>
<p>If it is a clean merge, no further work is necessary; else you'll get the (partly) merged file, and the two other versions just like with the both<i> variant, and (again) have to tell FSVS that the conflict is solved, by using the </i><b>resolve</b><i> command.</i></p>
<p><b>Note:</b></p>
<p>As in the subversion command line client svn<b> the auxiliary files are seen as new, although that might change in the future (so that they automatically get ignored).</b></p> <h3>Options regarding the 'merge' program</h3>
<p>Like with <b>diff</b>, the merge<b> operation is not done internally in FSVS.</b></p>
<p>To have better control</p>

<ul> <li>merge_prg<b>: The executable name, default 'merge'</b>.</li> <li>merge_opt<b>: The default options, default '-A'</b>.</li>
</ul>
<p>The option '-p'<b> is always used:</b></p>

<pre>    $merge_prg $merge_opt -p $file1 $common $file2
</pre> <h2>Options for commit</h2> <h3>Author</h3>
<p>You can specify an author to be used on commit. This option has a special behaviour; if the first character of the value is an '$'<b>, the value is replaced by the environment variable named.</b></p>
<p>Empty strings are ignored; that allows an /etc/fsvs/config<b> like this:</b></p>

<pre>  author=unknown
  author=$LOGNAME
  author=$SUDO_USER
</pre>
<p> <br/> where the last non-empty value is taken; and if your <b>.authorized_keys has lines like</b></p>

<pre>  environment='FSVS_AUTHOR=some_user' ssh-rsa ...
</pre>
<p> <br/> that would override the config values.</p>
<p><b>Note:</b></p>
<p>Your sshd_config<b> needs the PermitUserEnvironment</b> setting; you can also take a look at the AcceptEnv<b> and SendEnv</b> documentation.</p> <h3>Destination URL for commit</h3>
<p>If you defined multiple URLs for your working copy, FSVS needs to know which URL to commit to.</p>
<p>For this you would set commit_to<b> to the </b><b>name</b><b> of the URL; see this example:</b></p>

<pre>        fsvs urls N:master,P:10,http://... N:local,P:20,file:///...
        fsvs ci /etc/passwd -m 'New user defined' -ocommit_to=local
</pre> <h3>Doing empty commits</h3>
<p>In the default settings FSVS will happily create empty commits, ie. revisions without any changed entry. These just have a revision number, an author and a timestamp; this is nice if FSVS is run via CRON, and you want to see when FSVS gets run.</p>
<p>If you would like to avoid such revisions, set this option to no<b>; then such commits will be avoided.</b></p>
<p>Example:</p>

<pre>        fsvs commit -o empty_commit=no -m 'cron' /etc
</pre> <h3>Avoid commits without a commit message</h3>
<p>If you don't like the behaviour that FSVS does commits with an empty message received from $EDITOR<b> (eg if you found out that you don't want to commit after all), you can change this option to no</b>; then FSVS won't allow empty commit messages.</p>
<p>Example for the config file:</p>

<pre>        empty_message=no
</pre> <h3>Creating directories in the repository above the URL</h3>
<p>If you want to keep some data versioned, the first commit is normally the creation of the base directories <b>above</b> the given URL (to keep that data separate from the other repository data).</p>
<p>Previously this had to be done manually, ie. with a svn mkdir $URL --parents<b> or similar command.</b> <br/> <b> With the mkdir_base</b> option you can tell FSVS to create directories as needed; this is mostly useful on the first commit.</p>

<pre>        fsvs urls ...
        fsvs group 'group:ignore,./**'
        fsvs ci -m 'First post!' -o mkdir_base=yes</pre> <h3>Waiting for a time change after working copy operations</h3>
<p>If you're using FSVS in automated systems, you might see that changes that happen in the same second as a commit are not seen with <b>status</b> later; this is because the timestamp granularity of FSVS is 1 second.</p>
<p>For backward compatibility the default value is no<b> (don't delay). You can set it to any combination of</b></p>

<ul> <li>commit<b>,</b></li> <li>update<b>,</b></li> <li>revert<b> and/or</b></li> <li>checkout<b>;</b></li>
</ul>
<p>for yes<b> all of these actions are delayed until the clock seconds change.</b></p>
<p>Example how to set that option via an environment variable:</p>

<pre>        export FSVS_DELAY=commit,revert
</pre> <h2>Performance and tuning related options</h2> <h3>Change detection</h3>
<p>This options allows one to specify the trade-off between speed and accuracy.</p>
<p>A file with a changed size can immediately be known as changed; but if only the modification time is changed, this is not so easy. Per default FSVS does a MD5 check on the file in this case; if you don't want that, or if you want to do the checksum calculation for <b>every</b> file (in case a file has changed, but its mtime not), you can use this option to change FSVS' behaviour.</p>
<p>On the command line there's a shortcut for that: for every '-C'<b> another check in this option is chosen.</b></p>
<p>The recognized specifications are noneResets the check bitmask to 'no checks'. file_mtimeCheck files for modifications (via MD5) and directories for new entries, if the mtime is different - default dirCheck all directories for new entries, regardless of the timestamp. allfilesCheck <b>all</b> files with MD5 for changes (tripwire<b> -like operation). fullAll available checks.</b></p>
<p>You can give multiple options; they're accumulated unless overridden by none<b>.</b></p>

<pre>    fsvs -o change_check=allfiles status
</pre>
<p><b>Note:</b></p>
<p><i>commit</i> and <i>update</i> set additionally the dir<i> option, to avoid missing new files.</i></p> <h3>Avoiding expensive compares on ef cpfd 'copyfrom-detect'</h3>
<p>If you've got big files that are seen as new, doing the MD5 comparison can be time consuming. So there's the option copyfrom_exp<i> (for </i><i>'expensive'</i><i>, which takes the usual yes</i><i> (default) and no</i><i> arguments.</i></p>

<pre>        fsvs copyfrom-detect -o copyfrom_exp=no some_directory</pre> <h3>Getting grouping/ignore statistics</h3>
<p>If you need to ignore many entries of your working copy, you might find that the ignore pattern matching takes some valuable time. <br/> In order to optimize the order of your patterns you can specify this option to print the number of tests and matches for each pattern.</p>

<pre>        $ fsvs status -o group_stats=yes -q
        Grouping statistics (tested, matched, groupname, pattern):
        4705  80   ignore   group:ignore,.</pre>
<p>For optimizing you'll want to put often matching patterns at the front (to make them match sooner, and avoid unnecessary tests); but if you are using other groups than ignore<i> (like take</i>), you will have to take care to keep the patterns within a group together.</p>
<p>Please note that the first line shows how many entries were tested, and that the next lines differ by the number of matches entries for the current line, as all entries being tested against some pattern get tested for the next too, <b>unless they match the current pattern</b>.</p>
<p>This option is available for <b>status</b> and the <b>ignore test</b> commands.</p> <h2>Base configuration</h2> <h3>Path definitions for the config and WAA area</h3>
<p>The paths given here are used to store the persistent configuration data needed by FSVS; please see <b>Files used by fsvs</b> and <b>Priorities for option setting</b> for more details, and the <b>Using an alternate root directory</b> parameter as well as the <b>Recovery for a non-booting system</b> for further discussion.</p>

<pre>    FSVS_CONF=/home/user/.fsvs-conf fsvs -o waa=/home/user/.fsvs-waa st</pre>
<p><b>Note:</b></p>
<p>Please note that these paths can be given <b>only</b> as environment variables ($FSVS_CONF<b> resp. $FSVS_WAA</b>) or as command line parameter; settings in config files are ignored.</p> <h3>Configuration directory for the subversion libraries</h3>
<p>This path specifies where the subversion libraries should take their configuration data from; the most important aspect of that is authentication data, especially for certificate authentication.</p>
<p>The default value is $FSVS_CONF/svn/<b>.</b></p>
<p>/etc/fsvs/config<b> could have eg.</b></p>

<pre>    config_dir=/root/.subversion
</pre>
<p>Please note that this directory can hold an auth<b> directory, and the servers</b> and config<b> files.</b></p> <h3>Using an alternate root directory</h3>
<p>This is a path that is prepended to $FSVS_WAA<b> and $FSVS_CONF</b> (or their default values, see <b>Files used by fsvs</b>), if they do not already start with it, and it is cut off for the directory-name MD5 calculation.</p>
<p>When is that needed? Imagine that you've booted from some Live-CD like Knoppix; if you want to setup or restore a non-working system, you'd have to transfer all files needed by the FSVS binary to it, and then start in some kind of chroot<b> environment.</b></p>
<p>With this parameter you can tell FSVS that it should load its libraries from the current filesystem, but use the given path as root directory for its administrative data.</p>
<p>This is used for recovery; see the example in <b>Recovery for a non-booting system</b>.</p>
<p>So how does this work?</p>

<ul> <li>The internal data paths derived from $FSVS_WAA<b> and $FSVS_CONF</b> use the value given for softroot<b> as a base directory, if they do not already start with it.</b> <br/> <b> (If that creates a conflict for you, eg. in that you want to use /var</b> as the softroot<b>, and your $FSVS_WAA</b> should be /var/fsvs<b>, you can make the string comparison fail by using /./var</b> for either path.)</li> <li>When a directory name for $FSVS_CONF<b> or $FSVS_WAA</b> is derived from some file path, the part matching softroot<b> is cut off, so that the generated names match the situation after rebooting.</b></li>
</ul>
<p>Previously you'd have to <b>export</b> your data back to the filesystem and call <b>urls</b> 'fsvs urls'<b> and FSVS </b><b>sync-repos</b><b> again, to get the WAA data back.</b></p>
<p><b>Note:</b></p>
<p>A plain chroot()<b> would not work, as some needed programs (eg. the decoder for update, see </b><b>Special property names</b><b>) would not be available.</b></p><p>The easy way to understand softroot<b> is: If you want to do a chroot()</b> into the given directory (or boot with it as /<b>), you'll want this set.</b></p>
<p>As this value is used for finding the correct working copy root (by trying to find a <b>conf-path</b>, it cannot be set from a per-wc config file. Only the environment, global configuration or command line parameter make sense.</p> <h2>Debugging and diagnosing</h2>
<p>The next two options could be set in the global configuration file, to automatically get the last debug messages when an error happens.</p>
<p>To provide an easy way to get on-line debugging again, debug_output<b> and debug_buffer</b> are both reset to non-redirected, on-line output, if more than a single -d<b> is specified on the command line, like this:</b></p>

<pre>fsvs commit -m '...'  -d -d filenames
</pre>
<p>In this case you'll get a message telling you about that.</p> <h3>Destination for debug output</h3>
<p>You can specify the debug output destination with the option debug_output<b>. This can be a simple filename (which gets truncated on open), or, if it starts with a </b>|, a command that the output gets piped into.</p>
<p>If the destination cannot be opened (or none is given), debug output goes to STDOUT<b> (for easier tracing via less</b>).</p>
<p>Example:</p>

<pre>fsvs -o debug_output=/tmp/debug.out -d st /etc
</pre>
<p><b>Note:</b></p>
<p>That string is taken only once - at the first debug output line. So you have to use the correct order of parameters: -o debug_output=... -d<b>.</b></p>
<p>An example: writing the last 200 lines of debug output into a file.</p>

<pre>fsvs -o debug_output='| tail -200 &gt; /tmp/debug.log' -d ....
</pre> <h3>Using a debug buffer</h3>
<p>With the debug_buffer<b> option you can specify the size of a buffer (in kB) that is used to capture the output, and which gets printed automatically if an error occurs.</b></p>
<p>This must be done <b>before</b> debugging starts, like with the <b>debug_output</b> specification.</p>

<pre>fsvs -o debug_buffer=128 ...</pre>
<p><b>Note:</b></p>
<p>If this option is specified in the configuration file or via the environment, only the buffer is allocated; if it is used on the command line, debugging is automatically turned on, too.</p> <h3>Setting warning behaviour</h3>
<p>Please see the command line parameter <b>-W</b>, which is identical.</p>

<pre>    fsvs -o warning=diff-status=ignore</pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for fsvs from the source code.</p>
