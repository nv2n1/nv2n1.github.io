---
title: "WWW::Mediawiki::Client(3)"
name: "www-mediawiki-client"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mediawiki-client/"
description: "WWW::Mediawiki::Client – module providing a VCS like to MediaWiki"
---

<p>WWW::Mediawiki::Client – module providing a VCS like to MediaWiki</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Mediawiki::Client;
  my $filename = 'Subject.wiki';
  my $mvs = WWW::Mediawiki::Client-&gt;new(
      host =&gt; 'www.wikitravel.org'
  );
  # like cvs update
  $mvs-&gt;do_update($filename);
  # like cvs commit
  $mvs-&gt;do_commit($filename, $message);
  #aliases
  $mvs-&gt;do_up($filename);
  $mvs-&gt;do_com($filename, $message);</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Mediawiki::Client provides a very simple cvs-like interface for Mediawiki driven WikiWiki websites, such as &lt;http://www.wikitravel.org|Wikitravel&gt; or &lt;http://www.wikipedia.org|Wikipedia.&gt; The interface mimics the two most basic cvs commands: update and commit with similarly named methods. Each of these has a shorter alias, as in cvs.</p> <h2>CONSTANTS</h2>
<p><i>$VERSION</i><i></i></p> <h3>Update Status</h3>
<p><i>STATUS_UNKNOWN</i></p>
<p>Indicates that &quot;WWW::Mediawiki::Client&quot; has no information about the file.</p>
<p><i>STATUS_UNCHANGED</i></p>
<p>Indicates that niether the file nor the server page have changed.</p>
<p><i>STATUS_LOCAL_ADDED</i></p>
<p>Indicates that the file is new locally, and does not exist on the server.</p>
<p><i>STATUS_LOCAL_MODIFIED</i></p>
<p>Indicates that the file has been modified locally.</p>
<p><i>STATUS_SERVER_MODIFIED</i></p>
<p>Indicates that the server page was modified, and that the modifications have been successfully merged into the local file.</p>
<p><i>STATUS_CONFLICT</i></p>
<p>Indicates that there are conflicts in the local file resulting from a failed merge between the server page and the local file.</p> <h3>Option Settings</h3>
<p><i>OPT_YES</i></p>
<p>Indicates that the setting should always be applied.</p>
<p><i>OPT_NO</i></p>
<p>Indicates that the setting should never be applied.</p>
<p><i>OPT_DEFAULT</i></p>
<p>Indicates that the setting should be applied based on the user profile default on the Wikimedia server.</p>
<p><i>OPT_KEEP</i></p>
<p>Four-state options only. Indicates that the setting should not be changed from its current value on the server.</p> <h3>Mediawiki form widgets</h3>
<p><i>TEXTAREA_NAME</i></p>
<p><i>COMMENT_NAME</i></p>
<p><i>EDIT_SUBMIT_NAME</i></p>
<p><i>EDIT_SUBMIT_VALUE</i></p>
<p><i>EDIT_PREVIEW_NAME</i></p>
<p><i>EDIT_PREVIEW_VALUE</i></p>
<p><i>EDIT_TIME_NAME</i></p>
<p><i>EDIT_TOKEN_NAME</i></p>
<p><i>EDIT_WATCH_NAME</i></p>
<p><i>EDIT_MINOR_NAME</i></p>
<p><i>CHECKED</i></p>
<p><i>UNCHECKED</i></p>
<p><i>USERNAME_NAME</i></p>
<p><i>PASSWORD_NAME</i></p>
<p><i>REMEMBER_NAME</i></p>
<p><i>LOGIN_SUBMIT_NAME</i></p>
<p><i>LOGIN_SUBMIT_VALUE</i></p> <h3>Files</h3>
<p><i>CONFIG_FILE</i></p>

<pre>  .mediawiki
</pre>
<p><i>COOKIE_FILE</i></p>

<pre>  .mediawiki.cookies
</pre>
<p><i>SAVED_ATTRIBUTES</i></p>
<p>Controls which attributes get saved out to the config file.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>  my $mvs = WWW::Mediawiki::Client-&gt;new(host = 'www.wikitravel.org');
</pre>
<p>Accepts name-value pairs which will be used as initial values for any of the fields which have accessors below. Throws the same execptions as the accessor for any field named.</p> <h2>ACCESSORS</h2> <h3>host</h3>
<pre>  my $url = $mvs-&gt;host('www.wikipediea.org');
  my $url = $mvs-&gt;host('www.wikitravel.org');
</pre>
<p>The &quot;host&quot; is the name of the Mediawiki server from which you want to obtain content, and to which your submissions will be made. There is no default. This has to be set before attempting to use any of the methods which attempt to access the server.</p>
<p><b>Side Effects:</b></p>
<dl> 
<dt>Server defaults</dt> 
<dd>If WWW::Mediawiki::Client knows about the path settings for the Mediawiki installation you are trying to use then the various path fields will also be set as a side-effect.</dd> 
<dt>Trailing slashes</dt> 
<dd>Any trailing slashes are deleted <i>before</i> the value of &quot;host&quot; is set.</dd>
</dl> <h3>protocol</h3>
<pre>  my $url = $mvs-&gt;protocol('www.wikipediea.org');
  my $url = $mvs-&gt;protocol('www.wikitravel.org');
</pre>
<p>The &quot;protocol&quot; is the protocol used by the Mediawiki server from which you want to obtain content, and to which your submissions will be made. It can be one of &quot;http&quot; or &quot;https&quot; with the default value being http.</p>
<p><b>Side Effects:</b></p>
<dl> 
<dt>Server defaults</dt> 
<dd>If WWW::Mediawiki::Client knows about the settings for the Mediawiki installation you are trying to use then the various path fields will also be set as a side-effect.</dd>
</dl> <h3>language_code</h3>
<pre>  my $lang = $mvs-&gt;language_code($lang);
</pre>
<p>Most Mediawiki projects have multiple language versions. This field can be set to target a particular language version of the project the client is set up to address. When the &quot;filename_to_url&quot; and &quot;pagename_to_url&quot; methods encounter the text '__LANG__' in any part of their constructed URL the &quot;language_code&quot; will be substituted.</p>
<p>&quot;language_code&quot; defaults to 'en'.</p> <h3>space_substitute</h3>
<pre>  my $char = $mvs-&gt;space_substitute($char);
</pre>
<p>Mediawiki allows article names to have spaces, for instance the default Meidawiki main page is called &quot;Main Page&quot;. The spaces need to be converted for the URL, and to avoid the normal but somewhat difficult to read URL escape the Mediawiki software substitutes some other character. Wikipedia uses a '+', as in &quot;Main+Page&quot; and Wikitravel uses a '_' as in &quot;Main_page&quot;. WWW::Mediawiki::Client always writes wiki files using the '_', but converts them to whatever the &quot;space_substitute&quot; is set to for the URL.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::URLConstructionException</dt> 

</dl> <h3>escape_filenames</h3>
<pre>  my $char = $mvs-&gt;escape_filenames($do_escape);
</pre>
<p>Mediawiki allows article names to be in UTF-8 and most international Wikipedias use this feature. That leads us to UTF-8 encoded file names and not all filesystems can handle them. So you can set this option to some true value to make all your local file names with wiki articles URL-escaped.</p> <h3>wiki_path</h3>
<pre>  my $path = $mvs-&gt;wiki_path($path);
</pre>
<p>&quot;wiki_path&quot; is the path to the php page which handles all request to edit or submit a page, or to login. If you are using a Mediawiki site which WWW::Mediawiki::Client knows about this will be set for you when you set the &quot;host&quot;. Otherwise it defaults to the 'wiki/wiki.phtml' which is what you'll get if you follow the installation instructions that some with Mediawiki.</p>
<p><b>Side effects</b></p>
<dl> 
<dt>Leading slashes</dt> 
<dd>Leading slashes in any incoming value will be stripped.</dd>
</dl> <h3>encoding</h3>
<pre>  my $encoding = $mvs-&gt;encoding($encoding);
</pre>
<p>&quot;encoding&quot; is the charset in which the Mediawiki server expects uploaded content to be encoded. This should be set the first time you use do_login.</p> <h3>username</h3>
<pre>  my $url = $mvs-&gt;username($url);
</pre>
<p>The username to use if WWW::Mediawiki::Client is to log in to the Mediawiki server as a given user.</p> <h3>password</h3>
<pre>  my $url = $mvs-&gt;password($url);
</pre>
<p>The password to use if WWW::Mediawiki::Client is to log in to the Mediawiki server as a given user. Note that this password is sent <i>en clair</i>, so it's probably not a good idea to use an important one.</p> <h3>http_authorization_method</h3>
<pre>  my $method = $mvs-&gt;http_authorization_method($method);
</pre>
<p>The method used for HTTP access to the web server.</p>
<p>= over = item 'none'</p>
<p>(Default) Indicates that the server does not use HTTP Authorization. Most mediawiki's web servers use this value, which is to say that access to the mediawiki software is available to any client, even if the mediawiki software itself may further limit privileges.</p>
<p>= item 'Basic'</p>
<p>Use Basic HTTP Authorization. A mediawiki web server which is set up to use this option, will not allow the client to talk to the mediawiki software unless the username and password is included in the request. The mediawiki software might require an additional log in using the same information, or it might take the credentials from the web server using, e.g. http://www.mediawiki.org/wiki/Extension:AutomaticREMOTE_USER</p>
<p>Basic HTTP Authorization is considered insecure unless used over a secure channel such as https.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::URLConstructionException</dt> 

</dl> <h3>commit_message</h3>
<pre>  my $msg = $mvs-&gt;commit_message($msg);
</pre>
<p>A &quot;commit_message&quot; must be specified before &quot;do_commit&quot; can be run. This will be used as the comment when submitting pages to the Mediawiki server.</p> <h3>watch</h3>
<pre>  my $watch = $mvs-&gt;watch($watch);
</pre>
<p>Mediawiki allows users to add a page to thier watchlist at submit time using using the &quot;Watch this page&quot; checkbox. The field &quot;watch&quot; allows commits from this library to add or remove the page in question to/from your watchlist.</p>
<p>This is a four-state option:</p>
<dl> 
<dt>&quot;OPT_YES&quot;</dt> 
<dd>Always add pages to the watchlist.</dd> 
<dt>&quot;OPT_NO&quot;</dt> 
<dd>Remove pages from the watchlist.</dd> 
<dt>&quot;OPT_KEEP&quot;</dt> 
<dd>Maintain current watched state.</dd> 
<dt>&quot;OPT_DEFAULT&quot; (default)</dt> 
<dd>Adhere to user profile default on the server. Watched pages will always remain watched, and all other pages will be watched if the &quot;watch all pages by default&quot; option is enabled in the user profile.</dd>
</dl>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::InvalidOptionException</dt> 

</dl> <h3>minor_edit</h3>
<pre>  my $minor = $mvs-&gt;minor_edit($minor);
</pre>
<p>Mediawiki allows users to mark some of their edits as minor using the &quot;This is a minor edit&quot; checkbox. The field &quot;minor_edit&quot; allows a commit from the mediawiki client to be marked as a minor edit.</p>
<p>This is a three-state option:</p>
<dl> 
<dt>&quot;OPT_YES&quot;</dt> 
<dd>Always declare change as minor.</dd> 
<dt>&quot;OPT_NO&quot;</dt> 
<dd>Never declare change as minor.</dd> 
<dt>&quot;OPT_DEFAULT&quot; (default)</dt> 
<dd>Adhere to user profile default on the server. Edits will be marked as minor if the &quot;minor changes by default&quot; option is enabled in the user profile.</dd>
</dl>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::InvalidOptionException</dt> 

</dl> <h3>status</h3>
<pre>  my %status = $mvs-&gt;status;
</pre>
<p>This field will be empty until do_update has been called, after which it will be set to a hash of &quot;filename&quot; =&gt; &quot;status&quot; pairs. Each &quot;status&quot; will be one of the following (see CONSTANTS for discriptions):</p>
<dl> 
<dt>WWW::Mediawiki::Client::STATUS_UNKNOWN;</dt> 
 
<dt>WWW::Mediawiki::Client::STATUS_UNCHANGED;</dt> 
 
<dt>WWW::Mediawiki::Client::STATUS_LOCAL_ADDED;</dt> 
 
<dt>WWW::Mediawiki::Client::STATUS_LOCAL_MODIFIED;</dt> 
 
<dt>WWW::Mediawiki::Client::STATUS_SERVER_MODIFIED;</dt> 
 
<dt>WWW::Mediawiki::Client::STATUS_CONFLICT;</dt> 

</dl> <h3>site_url DEPRICATED</h3>
<pre>  my $url = $mvs-&gt;site_url($url);
</pre>
<p>The site URL is the base url for reaching the Mediawiki server who's content you wish to edit. This field is now depricated in favor of the &quot;host&quot; field which is basically the same thing without the protocol string.</p>
<p><b>Side Effects:</b></p>
<dl> 
<dt>Server defaults</dt> 
<dd>If WWW::Mediawiki::Client knows about the path settings for the Mediawiki installation you are trying to use then the various path fields will also be set as a side-effect.</dd> 
<dt>Trailing slashes</dt> 
<dd>Any trailing slashes are deleted <i>before</i> the value of &quot;site_url&quot; is set.</dd>
</dl> <h2>Instance Methods</h2> <h3>do_login</h3>
<pre>  $mvs-&gt;do_login;
</pre>
<p>The &quot;do_login&quot; method operates like the cvs login command. The &quot;host&quot;, &quot;username&quot;, and &quot;password&quot; attributes must be set before attempting to login. Once &quot;do_login&quot; has been called successfully any successful commit from the same directory will be logged in the Mediawiki server as having been done by &quot;username&quot;.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::AuthException</dt> 
 
<dt>WWW::Mediawiki::Client::CookieJarException</dt> 
 
<dt>WWW::Mediawiki::Client::LoginException</dt> 
 
<dt>WWW::Mediawiki::Client::URLConstructionException</dt> 

</dl> <h3>do_li</h3>
<pre>  $mvs-&gt;do_li;
</pre>
<p>An alias for &quot;do_login&quot;.</p> <h3>do_update</h3>
<pre>  $self-&gt;do_update($filename, ...);
</pre>
<p>The &quot;do_update&quot; method operates like a much-simplified version of the cvs update command. The argument is a list of filenames, whose contents will be compared to the version on the WikiMedia server and to a locally stored reference copy. Lines which have changed only in the server version will be merged into the local version, while lines which have changed in both the server and local version will be flagged as possible conflicts, and marked as such, somewhate in the manner of cvs (actually this syntax comes from the default conflict behavior of VCS::Lite):</p>

<pre>  ********************Start of conflict 1  Insert to Primary, Insert to Secondary ************************************************************
  The line as it appears on the server
  ****************************************************************************************************
  The line as it appears locally
  ********************End of conflict 1********************************************************************************
</pre>
<p>After the merging, and conflict marking is complete the server version will be copied into the reference version.</p>
<p>If either the reference version or the local version are empty, or if either file does not exist they will both be created as a copy of the current server version.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::URLConstructionException</dt> 
 
<dt>WWW::Mediawiki::Client::FileAccessException</dt> 
 
<dt>WWW::Mediawiki::Client::FileTypeException</dt> 
 
<dt>WWW::Mediawiki::Client::ServerPageException</dt> 
 
<dt>WWW::Mediawiki::Client::AbsoluteFileNameException</dt> 

</dl> <h3>do_up</h3>
<p>An alias for &quot;do_update&quot;.</p> <h3>do_commit</h3>
<pre>  $self-&gt;do_commit($filename);
</pre>
<p>As with &quot;do_update&quot; the &quot;do_commit&quot; method operates like a much simplified version of the cvs commit command. Again, the argument is a filename. In keeping with the operation of cvs, &quot;do_commit&quot; does not automatically do an update, but does check the server version against the local reference copy, throwing an error if the server version has changed, thus forcing the user to do an update. A different error is thrown if the conflict pattern sometimes created by &quot;do_update&quot; is found.</p>
<p>After the error checking is done the local copy is submitted to the server, and, if all goes well, copied to the local reference version.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::CommitMessageException</dt> 
 
<dt>WWW::Mediawiki::Client::ConflictsPresentException</dt> 
 
<dt>WWW::Mediawiki::Client::FileAccessException</dt> 
 
<dt>WWW::Mediawiki::Client::FileTypeException</dt> 
 
<dt>WWW::Mediawiki::Client::URLConstructionException</dt> 
 
<dt>WWW::Mediawiki::Client::UpdateNeededException</dt> 
 
<dt>WWW::Mediawiki::Client::InvalidOptionException</dt> 

</dl> <h3>do_com</h3>
<p>This is an alias for &quot;do_commit&quot;.</p> <h3>do_preview</h3>
<pre>  $self-&gt;do_preview($filename);
</pre>
<p>The &quot;do_preview&quot; method is a non-writing version of the &quot;do_commit&quot; method. It uploads the given filename to test its formatting. Its behaviour and arguments are identical to &quot;do_commit&quot;.</p>
<p>The behaviour of &quot;do_preview&quot; is currently based on the environment. If &quot;MVS_BROWSER&quot; is set, this program (typically a web browser) will be launched on a temporary file. Otherwise, the preview will be saved to the file specified by the &quot;MVS_PREVIEW&quot; variable, or preview.html if this is unset. This behaviour is considered a prototype for future functionality, and is &quot;subject to change&quot; in the near future.</p>
<p>Returns the name of the preview file, or undef if the file was sent to a web browser.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::ConflictsPresentException</dt> 
 
<dt>WWW::Mediawiki::Client::FileAccessException</dt> 
 
<dt>WWW::Mediawiki::Client::FileTypeException</dt> 
 
<dt>WWW::Mediawiki::Client::URLConstructionException</dt> 
 
<dt>WWW::Mediawiki::Client::UpdateNeededException</dt> 

</dl> <h3>do_clean</h3>
<pre>  $self-&gt;do_clean;
</pre>
<p>Removes all reference files under the current directory that have no corresponding Wiki files.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::FileAccessException</dt> 

</dl> <h3>save_state</h3>
<pre>  $mvs-&gt;save_state;
</pre>
<p>Saves the current state of the wmc object in the current working directory.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::FileAccessException</dt> 

</dl> <h3>load_state</h3>
<pre>  $mvs = $mvs-&gt;load_state;
</pre>
<p>Loads the state of the wmc object from that saved in the current working directory.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::CorruptedConfigFileException</dt> 

</dl> <h3>get_server_page</h3>
<pre>  my $wikitext = $mvs-&gt;get_server_page($pagename);
</pre>
<p>Returns the wikitext of the given Mediawiki page name.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::ServerPageException</dt> 

</dl> <h3>get_local_page</h3>
<pre>  my $wikitext = $mvs-&gt;get_local_page($filename);
</pre>
<p>Returns the wikitext from the given local file;</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::FileAccessException</dt> 
 
<dt>WWW::Mediawiki::Client::FileTypeException</dt> 
 
<dt>WWW::Mediawiki::Client::AbsoluteFileNameException</dt> 

</dl> <h3>pagename_to_url</h3>
<pre>  my $url = $mvs-&gt;pagename_to_url($pagename);
</pre>
<p>Returns the url at which a given pagename will be found on the Mediawiki server to which this instance of points.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::URLConstructionException;</dt> 

</dl> <h3>filename_to_pagename</h3>
<pre>  my $pagename = $mvs-&gt;filname_to_pagename($filename);
</pre>
<p>Returns the cooresponding server page name given a filename.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::AbsoluteFileNameException</dt> 
 
<dt>WWW::Mediawiki::Client::FileTypeException</dt> 

</dl> <h3>filename_to_url</h3>
<pre>  my $pagename = $mvs-&gt;filname_to_url($filename);
</pre>
<p>Returns the cooresponding server URL given a filename.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>WWW::Mediawiki::Client::AbsoluteFileNameException</dt> 
 
<dt>WWW::Mediawiki::Client::FileTypeException</dt> 

</dl> <h3>pagename_to_filename</h3>
<pre>  my $filename = $mvs-&gt;pagename_to_filename($pagename);
</pre>
<p>Returns a local filename which cooresponds to the given Mediawiki page name.</p> <h3>url_to_filename</h3>
<pre>  my $filename = $mvs-&gt;url_to_filename($url);
</pre>
<p>Returns the local filename which cooresponds to a given URL.</p> <h3>list_wiki_files</h3>
<pre>  @filenames = $mvs-&gt;list_wiki_files;
</pre>
<p>Returns a recursive list of all wikitext files in the local repository.</p> <h2>BUGS</h2>
<p>Please submit bug reports to the CPAN bug tracker at &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=WWW-Mediawiki-Client&gt;.</p> <h2>DISCUSSION</h2>
<p>There is a discussion list. You can subscribe or read the archives at: &lt;http://www.geekhive.net/cgi-bin/mailman/listinfo/www-mediawiki-client-l&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Mark Jaroski &lt;mark@geekhive.net&gt;</dt> 
<dd>Original author, maintainer</dd> 
<dt>Mike Wesemann &lt;mike@fhi-berlin.mpg.de&gt;</dt> 
<dd>Added support for Mediawiki 1.3.10+ edit tokens</dd> 
<dt>Bernhard Kaindl &lt;bkaindl@ffii.org&gt;</dt> 
<dd>Improved error messages.</dd> 
<dt>Oleg Alexandrov &lt;aoleg@math.ucla.edu&gt;, Thomas Widmann &lt;twid@bibulus.org&gt;</dt> 
<dd>Bug reports and feedback.</dd> 
<dt>Adrian Irving-Beer &lt;wisq@wisq.net&gt;</dt> 
<dd>Preview support, export support for multi-page update, more 'minor' and 'watch' settings, and bug reports.</dd> 
<dt>Nicolas Brouard &lt;nicolas.brouard@libertysurf.fr&gt;</dt> 
<dd>Fixed content-type bug.</dd> 
<dt>Alex Kapranoff &lt;alex@kapranoff.ru&gt;</dt> 
<dd>Added &quot;escape_filename&quot; in order to support UTF-8 filenames on filesystems lacking UTF-8 support.</dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (c) 2004-2006 Mark Jaroski.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 614:</dt> 
<dd>=back without =over</dd>
</dl>
