---
title: "mvs(1)"
name: "mvs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mvs/"
description: "mvs – A command line Mediawiki client"
---

<p>mvs – A command line Mediawiki client</p> <h2>SYNOPSIS</h2>
<pre><code>  mvs [Options] command [Options] [filename]
  mvs -h|--help
  mvs --version
  mvs -D
  mkdir wikistuff
  cd wikistuff
  mvs login [-q|-v] [-T] [-d &lt;wikihost&gt;] [-l language_code ] [-u &lt;username&gt;] [-p &lt;password&gt; ] [-b] [-w &lt;wiki_path&gt;]
  mvs update [-q|-v] [&lt;file&gt; ..]
  mvs up [[-q|-v] &lt;file&gt; ..]
  mvs commit [-q|-v] [-M] [-W] -m "commit message" &lt;file&gt;
  mvs com [-q|-v] [-M] [-W] -m "commit message" &lt;file&gt;
  mvs preview [-q|-v] [-M] [-W] [-m "commit message"] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;mvs&quot; is a command line client whose purpose is to simplify offline editing of Wiki content. It allows you to get any number of pages from a given Mediawiki site, edit the pages with any editor, get and merge any concurrent updates of the pages, and then safely commit the users own changes back to the version of the page on the server.</p>
<p>The &quot;mvs&quot; commands which take a filename argument only accept a single filename as so to avoid taking up too much server bandwidth.</p>
<p><b>Note:</b>Users of &quot;mvs&quot; from before version 0.27 will notice that in this documentation the options are mostly listed after the &quot;mvs&quot; sub-command. This makes &quot;mvs&quot; behave more like &quot;cvs&quot;, &quot;svn&quot;, or &quot;tla&quot;, and so should make it easier for people who are used to using those programs. If you prefer to use &quot;mvs&quot; the old way, that will still work, at least for the next few versions.</p> <h2>QUICKSTART</h2> <h3>Step 1: Create an account on the Mediawiki server.</h3>
<p>This should be done the normal way, by visiting the Mediawiki website to which you want to contribute and creating a new account, setting the preferences, etc.</p>
<p>It should hopefully go without saying that you will want to become familiar with the editorial, usage, and copyright guidelines of the site. You should probably also make some contributions through the normal UI, and learn about following recent changes before contributing using mvs.</p>
<p>In addition for the sake of this test you should already have a user page like User:&lt;username&gt; with something on it, where &lt;username&gt; is the user name with which you established the account.</p> <h3>Step 2: Create a working directory</h3>
<p>&quot;mvs&quot; works with Mediawiki formatted files with a &quot;.wiki&quot; extension and which are stored together with server information in a <i>working directory</i>. You will have to have <i>at least</i> one working directory for each Mediawiki site to which you contribute.</p>
<p>Simply use &quot;mkdir&quot; or the equivalent to make a new directory, and then before cd into that directory.</p>

<pre>  mkdir wikitravel.en
  cd wikitravel.en
</pre>
<p>All of the operations below should be done from this directory.</p> <h3>Step 3: Login using &quot;mvs login&quot;</h3>
<p>To use login you will need to know the <i>host</i>name for the Mediawiki site to which you want to contribute.</p>

<pre>  www.wikitravel.org
</pre>
<p>Now use the <i>host</i> with your username and password to login.</p>

<pre>  mvs login -d www.wikitravel.org -u &lt;username&gt; -p 'secret'
</pre>
<p>If &quot;mvs&quot; knows about your Mediawiki host it will set set the &quot;wiki_path&quot; to the correct default for that server. In this case it will also be able to select the language version of that Wiki for you if you specify a &quot;language_code&quot;:</p>

<pre>  mvs login -d www.wikitravel.org -l fr -u &lt;username&gt; -p 'secret'
</pre>
<p>The code must match the one which your wiki host uses for a given language, and of course the language version must exist for the given host.</p>
<p>If the wiki requires Basic HTTP Authentication, use -b.</p>
<p>If your Mediawiki install uses a nonstandard path to the wiki script you can specify it on login. The path to the wiki script is the part of the URL after the host name, and before the '?':</p>

<pre>  mvs login \
    -d www.wikitravel.org \
    -u &lt;username&gt; \
    -p 'secret' \
    -w 'mw/wiki.phtml'
</pre>
<p>You can change the edit and action paths in the created .mediawiki file after successful login accordingly.</p>
<p>Now anything you submit to the Mediawiki server will be credited to user &quot;&lt;username&gt;&quot;.</p>
<p><b>NOTE:</b> If you have been using an earlier version of &quot;mvs&quot; you should probably delete the .mediawiki file in your working directory.</p> <h3>Step 4: Use &quot;mvs update&quot; to fetch one or more working files</h3>
<p>You can fetch existing material off of the site, or create new pages with &quot;mvs update&quot;, remembering that your files will need a &quot;.wiki&quot; extension:</p>

<pre>  mvs update User:&lt;username&gt;.wiki User:&lt;username&gt;/Test_Page.wiki
</pre>
<p>This should produce the output:</p>

<pre>  U User:&lt;username&gt;.wiki
  A User:&lt;username&gt;/Test_Page.wiki
</pre>
<p>The U (for Updated) means that User:&lt;username&gt; was found on the server and its contents inserted into the local files. The A (for Added) means that the User:&lt;username&gt;/Test_Page.wiki page does not yet exist on the server, and will be added when you run &quot;mvs commit&quot;.</p>
<p>Note that both of the pages we are working with are within <i>your</i> User Namespace. It's probably a good idea to restrict yourself to working with such pages while you are experimenting with &quot;mvs&quot;</p> <h3>Step 5: Edit the files to make corrections and contributions</h3>
<p>Use your favorite text editor to edit the files. You might want to check out this page to see if there is a Mediawiki syntax highlighting file for your editor:</p>

<pre>  http://en.wikipedia.org/wiki/Wikipedia:Syntax_highlighting
</pre>
<p>Of course if you don't find a highlighting file for you editor you are welcome to create one and submit it to the page above.</p> <h3>Step 6: Use &quot;mvs commit&quot; to submit your changes</h3>
<p>When you are done editing a file and would like to submit your changes to the wiki server use &quot;mvs commit&quot; to do so:</p>

<pre>  mvs commit -m 'commit message' User:&lt;username&gt;.wiki
</pre>
<p>Where 'commit message' is whatever you want to say about the changes you are submitting and why. You must provide a commit message or &quot;mvs commit&quot; will fail. You might also find that &quot;mvs commit&quot; fails complaining that the file has changed on the server. If this is the case you will need to use &quot;mvs update&quot; again to get the most recent changes.</p> <h3>Step 7: Update your wiki files</h3>
<p>You can use &quot;mvs update&quot; again at any time to reconcile any of your files with the most recent changes from the server. Your changes <i>will not</i> be overwritten, but rather &quot;mvs&quot; will try to merge any server changes into the files as they exist in your working directory. Note that update and commit only work on one file at a time, as so to help prevent accidents and server congestion.</p>
<p>If for some reason there is a conflict, i.e. you and someone else have made changes which appear to be incompatible, and cannot be resolved then your file will contain a <i>conflict message</i>, as detailed in the documentation for &quot;mvs update&quot; below. You <i>must</i> resolve any conflicts <i>before</i> attempting to use &quot;mvs commit&quot; on the file. This is usually a very simple matter of choosing one version of the change or another. You should use your best judgement, consulting the relevant &quot;Talk:&quot; page to try to work out an agreement with the other contributor in cases where you just simply disagree.</p> <h3>Repeat</h3>
<p>You can continue editing and committing changes with the files in your working directory. It might be a good idea for you to eventually create multiple working directories per site, perhaps grouping them by subject. This will work fine with &quot;mvs&quot; since it does <i>not</i> need to have a complete copy of all of the pages from a given server in a given working directory to work.</p> <h2>CHARACTER ENCODING</h2>
<p>All of your &quot;.wiki&quot; files should be stored with UTF-8 encoding. Upon login to a given server mvs will determine the encoding used by that server, and will upload in that encoding only. For servers using non-UTF-8 character sets you should use HTML entities for any character you want to represent which is outside of the server's character set. This includes the english Wikipedia. Most newer Mediawiki sites however do use UTF-8, on these sites HTML entities are <i>never</i> needed.</p> <h2>ARGUMENTS</h2> <h3>Commands</h3>
<p>The first argument after the options should be one of the following two commands:</p>
<dl> 
<dt>mvs login</dt> 
<dd>Allows the user to login to the Mediawiki server using an <i>existing</i> login and password for that server. After calling &quot;login&quot; all &quot;commit&quot;s from the same working directory will be logged as from the logged-in user.</dd> 
<dt>mvs update</dt> 
<dd>Updates the specified file[s] with content from the Mediawiki server. If a file does not exist it is created and populated with the current online version. If there is no online version, the file either created and left blank, or just left as it is. If there is content in both the specified file and in the corresponding Wiki page, an attempt is made to merge the two, line by line. Files which are the same as the server version are ignored. <p>If no filenames are given on the command line, all visible files with the .wiki extension are processed.</p> <p>Conflicting changes to a given line are detected on the basis of the date of the most recent update of the local file and date of the most recent change to the online Wiki page. If a line has changed in both the online page and the local file it is flagged as a conflict, as in CVS, but with a slightly different syntax:</p>  <pre>  ********************Start of conflict 1  Insert to Primary, Insert to Secondary ************************************************************
  The line as it appears on the server
  ****************************************************************************************************
  The line as it appears locally
  ********************End of conflict 1********************************************************************************
    </pre> <p>&quot;mvs update&quot; reports the status of files which it touches to STDERR with a letter indicating the file status, and then name of the file, again like CVS. The status letters are:</p> </dd>
</dl> <dl> 
<dt>= (Unchanged)</dt> 
<dd>The file is the same as the page on the server.</dd> 
<dt>A (Added)</dt> 
<dd>The file will become a new page on the wiki server.</dd> 
<dt>M (Modified)</dt> 
<dd>The file has been modified locally.</dd> 
<dt>U (Updated)</dt> 
<dd>The file has been updated with changes from the wiki server.</dd> 
<dt>C (Conflicts)</dt> 
<dd>The file contains conflict markers.</dd> 
<dt>? (Unknown)</dt> 
<dd>Neither the file, nor a corresponding server page exist.</dd>
</dl> 
<dl> 
<dt>commit</dt> 
<dd>Commits any changes in the specified local file to the Wiki site. A check is made first to make sure that there are no changes on the server more recent than the most recent update. Nothing will be comitted if the file and server version are identical. <p>When running &quot;mvs commit&quot; you <i>must</i> use the &quot;-m&quot; flag to send a commit message to the Mediawiki server. e.g.:</p>  <pre>  mvs commit -m 'Added Hotel Eldorado' Paris.wiki
    </pre> </dd> 
<dt>preview</dt> 
<dd>This command functions identically to &quot;mvs commit&quot;, except that nothing is actually committed. Instead, the file is uploaded and the Mediawiki server sends back a formatted preview. The &quot;-m&quot; flag is optional. If you set the MVS_BROWSER environmental variable to the path and filename of your favorite browser, mvs will launch it with the preview page.</dd> 
<dt>clean</dt> 
<dd>This command removes any local version reference files relating to pages you've deleted.  <pre>  rm Paris.wiki
  mvs clean
    </pre> </dd>
</dl> <h3>File names</h3>
<p>Any additional arguments are taken as <i>local</i> filenames to be processed. The local filename of a given Mediawiki page will be the same as its URL encoded name with the extension &quot;.wiki&quot;. If no arguments are given then any filenames with the &quot;wiki&quot; extension and under the current directory are processed.</p> <h2>OPTIONS</h2> <h3>-h</h3>
<p>Display usage information.</p> <h3>-D</h3>
<p>Print information about known Mediawiki servers, then exit.</p> <h3>-q</h3>
<p>Causes the command to be quiet. Informational messages are suppressed.</p> <h3>-u &quot;&lt;username&gt;&quot;</h3>
<p>Specifies a username for &quot;mvs login&quot;.</p> <h3>-p &quot;&lt;password&gt;&quot;</h3>
<p>Specifies a password for &quot;mvs login&quot;.</p> <h3>-l &quot;&lt;language_code&gt;&quot;</h3>
<p>The language code the wiki server uses to differentiate between language versions.</p> <h3>-m &quot;&lt;your message&gt;&quot;</h3>
<p>A commit message for &quot;mvs commit&quot;. Use this to explain the nature of your changes.</p> <h3>-s &quot;&lt;your message&gt;&quot;</h3>
<p>Same as &quot;-m&quot;</p> <h3>--minor &lt;yes|no|default&gt;</h3>
<p>Choose whether to mark change as a minor edit. The default is to mark changes as minor if the Mediawiki user profile is set to do so by default. Use this when committing a change with &quot;mvs commit&quot; or previewing with &quot;mvs preview&quot;.</p> <h3>-M</h3>
<p>Same as &quot;--minor yes&quot;.</p> <h3>--watch &lt;yes|no|keep|default&gt;</h3>
<p>Choose whether to add the edited page to your watchlist. Specifying &quot;keep&quot; will maintain the current watched status. The default is to watch the page if it is already being watched, or if the Mediawiki user profile is set to do so by default. Use this when committing a change with &quot;mvs commit&quot; or previewing with &quot;mvs preview&quot;.</p> <h3>-W</h3>
<p>Same as &quot;--watch yes&quot;.</p> <h3>-w &quot;&lt;wiki path&gt;&quot;</h3>
<p>The path on the given &quot;host&quot; to the Mediawiki script. This defaults to <i>wiki/wiki.phtml</i> which is correct for a vanilla install of Mediawiki 1.4.x.</p> <h3>-v</h3>
<p>Verbose. If this is set &quot;mvs&quot; will give you lots of extra information about what it's doing. The -q flag overrides this.</p> <h2>ENVIRONMENTAL VARIABLES</h2> <h3>MVS_BROWSER</h3>
<p>The browser you prefer to use for previewing changes.</p> <h3>HTTP_PROXY</h3>
<p>A proxy server to use (if any), expressed as a standard URL, something like this:</p>

<pre>  export HTTP_PROXY=http://[username:password@]proxy.myorg.org:8080
</pre> <h2>CAVEATS</h2>
<p>This is an early version of this program. Future versions may have major differences which will effect your ability to use them interchangeably with this one. In particular the initial &quot;command&quot; arguments may become options and the handling of conflicts might change dramatically.</p> <h2>BUGS</h2>
<p>Please submit bug reports to the CPAN bug tracker at &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=WWW-Mediawiki-Client&gt;.</p> <h2>DISCUSSION</h2>
<p>There is a discussion list. You can subscribe or read the archives at: &lt;http://www.geekhive.net/cgi-bin/mailman/listinfo/www-mediawiki-client-l&gt;</p> <h2>SEE ALSO</h2> <h3>Mediawiki</h3>
<p>&lt;http://www.wikimedia.org|Mediawiki&gt;</p> <h3>CVS</h3>
<p>http://www.cvs.org</p> <h2>AUTHORS</h2>
<dl> 
<dt>Mark Jaroski &lt;mark@geekhive.net&gt;</dt> 
 
<dt>Bernhard Kaindl &lt;bkaindl@ffii.org&gt;</dt> 
<dd>Improved error and usage messages.</dd> 
<dt>Oleg Alexandrov &lt;aoleg@math.ucla.edu&gt;, Thomas Widmann &lt;twid@bibulus.org&gt;</dt> 
<dd>Bug reports and feedback.</dd> 
<dt>Adrian Irving-Beer &lt;wisq@wisq.net&gt;</dt> 
<dd>Preview support, export support for multi-page update, more 'minor' and 'watch' settings, and bug reports.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>(C) Copyright 2004-2005, Mark Jaroski</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 649:</dt> 
<dd>alternative text 'http://www.cvs.org' contains non-escaped | or /</dd>
</dl>
