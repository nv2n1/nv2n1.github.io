---
title: "audiolink(1)"
name: "audiolink"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audiolink/"
description: "audiolink – Create AudioLink config file, databases and tables"
---

<p>audiolink – Create AudioLink config file, databases and tables</p> <h2>SYNOPSIS</h2>
<pre><code>audiolink [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>AudioLink is a set of programs which help you manage your music collection. It makes searching for music on your local storage media easier and faster. Your searches can include a variety of criteria, like male artists, female artists, band, genre, etc.</p>
<p>It supports music files of MP3 and Ogg Vorbis formats.</p>
<p><b>audiolink</b> assists you in creating a configuration file for oft-used options passed to the AudioLink programs and creating the MySQL database and tables which the AudioLink programs, <b>alfilldb</b>(1) and <b>alsearch</b>(1) use.</p>
<p>The options specified on the command prompt override the options specified in the config file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Brief usage information</dd> 
<dt><b>--host</b>=<i>xxx</i></dt> 
<dd>Connects to the MySQL server on the target host. Default is localhost.</dd> 
<dt><b>--pass</b>=<i>xxx</i></dt> 
<dd>Password for the database</dd> 
<dt><b>--user</b>=<i>xxx</i></dt> 
<dd>Username for the database</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display extra information about what's going on</dd>
</dl> <h2>MORE INFORMATION</h2>
<p>The user and password fields for the database have to be specified. There are three ways of doing this:</p>
<dl> 
<dt>1. Command-line arguments</dt> 
<dd>By specifying them via the --user and --pass command-line arguments to the programs: <p>&quot;alfilldb --user=mysql_username --pass=mysql_password --prompt=basic /songs/&quot;</p> <p>&quot;alsearch --user=mysql_username --pass=mysql_password --artist=kishore --td=/songs/kishore&quot;</p> </dd> 
<dt>2. Environment variables</dt> 
<dd>Setting the DBI_USER and DBI_PASS environment variables: <p>If you are using bash, ksh, zsh or sh do this:</p> <p>&quot;export DBI_USER=mysql_username&quot;</p> <p>&quot;export DBI_PASS=mysql_password&quot;</p> <p>If you are using csh or tcsh, do this:</p> <p>&quot;setenv DBI_USER mysql_username&quot;</p> <p>&quot;setenv DBI_USER mysql_password&quot;</p> <p>Consult the man page of the respective shell interpreter that you use for help on environment variables.</p> </dd> 
<dt>3. Config file</dt> 
<dd>Specifying them in the config file (the most convenient). The config file is stored in each user's home directory in the <i>~/.audiolink/config</i> location.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The AudioLink configuration file <i>config</i> resides in the <i>.audiolink/</i> directory in the user's home directory (<i>$HOME</i><i>/.audiolink/config</i>).</p>
<p>The format of the current config file is pretty easy to understand: Just put in &quot;a = b&quot; on separate lines for all the options you want the AudioLink scripts to use by default. Here, a is the option name, like user, password, host, etc., and b is the value you wish to associate the option with. For example, to set the username for accessing the database to 'root', you would put this in the config file:</p>
<p>&quot;user = root&quot;</p> <h2>SEE ALSO</h2>
<p>L&lt;alfilldb(1)&gt;, L&lt;alsearch(1)&gt; The current version of this man page is available on the AudioLink website at &lt;http://audiolink.sourceforge.net/&gt;.</p> <h2>BUGS</h2>
<p>Report bugs related to the AudioLink software or the man pages to the audiolink-devel mailing list &lt;audiolink-devel@lists.sourceforge.net&gt;.</p> <h2>AUTHOR</h2>
<p>This manual page is written and maintained by Amit Shah &lt;amitshah@gmx.net&gt;</p> <h2>COPYRIGHT</h2>
<p>The AudioLink package is Copyright (C) 2003, Amit Shah &lt;amitshah@gmx.net&gt;. All the programs and the documentation that come as part of AudioLink are licensed by the GNU General Public License v2 (GPLv2).</p>
