---
title: "File::HomeDir(3)"
name: "file-homedir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-homedir/"
description: "File::HomeDir – Find your home and other directories on any platform"
---

<p>File::HomeDir – Find your home and other directories on any platform</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::HomeDir;
  
  # Modern Interface (Current User)
  $home     = File::HomeDir-&gt;my_home;
  $desktop  = File::HomeDir-&gt;my_desktop;
  $docs     = File::HomeDir-&gt;my_documents;
  $music    = File::HomeDir-&gt;my_music;
  $pics     = File::HomeDir-&gt;my_pictures;
  $videos   = File::HomeDir-&gt;my_videos;
  $data     = File::HomeDir-&gt;my_data;
  $dist     = File::HomeDir-&gt;my_dist_data('File-HomeDir');
  $dist     = File::HomeDir-&gt;my_dist_config('File-HomeDir');
  
  # Modern Interface (Other Users)
  $home    = File::HomeDir-&gt;users_home('foo');
  $desktop = File::HomeDir-&gt;users_desktop('foo');
  $docs    = File::HomeDir-&gt;users_documents('foo');
  $music   = File::HomeDir-&gt;users_music('foo');
  $pics    = File::HomeDir-&gt;users_pictures('foo');
  $video   = File::HomeDir-&gt;users_videos('foo');
  $data    = File::HomeDir-&gt;users_data('foo');</code></pre><h2>DESCRIPTION</h2>
<p><b>File::HomeDir</b> is a module for locating the directories that are &quot;owned&quot; by a user (typically your user) and to solve the various issues that arise trying to find them consistently across a wide variety of platforms.</p>
<p>The end result is a single API that can find your resources on any platform, making it relatively trivial to create Perl software that works elegantly and correctly no matter where you run it.</p> <h3>Platform Neutrality</h3>
<p>In the Unix world, many different types of data can be mixed together in your home directory (although on some Unix platforms this is no longer the case, particularly for &quot;desktop&quot;-oriented platforms).</p>
<p>On some non-Unix platforms, separate directories are allocated for different types of data and have been for a long time.</p>
<p>When writing applications on top of <b>File::HomeDir</b>, you should thus always try to use the most specific method you can. User documents should be saved in &quot;my_documents&quot;, data that supports an application but isn't normally editing by the user directory should go into &quot;my_data&quot;.</p>
<p>On platforms that do not make any distinction, all these different methods will harmlessly degrade to the main home directory, but on platforms that care <b>File::HomeDir</b> will always try to Do The Right Thing(tm).</p> <h2>METHODS</h2>
<p>Two types of methods are provided. The &quot;my_method&quot; series of methods for finding resources for the current user, and the &quot;users_method&quot; (read as &quot;user's method&quot;) series for finding resources for arbitrary users.</p>
<p>This split is necessary, as on most platforms it is <b>much</b> easier to find information about the current user compared to other users, and indeed on a number you cannot find out information such as &quot;users_desktop&quot; at all, due to security restrictions.</p>
<p>All methods will double check (using a &quot;-d&quot; test) that a directory actually exists before returning it, so you may trust in the values that are returned (subject to the usual caveats of race conditions of directories being deleted at the moment between a directory being returned and you using it).</p>
<p>However, because in some cases platforms may not support the concept of home directories at all, any method may return &quot;undef&quot; (both in scalar and list context) to indicate that there is no matching directory on the system.</p>
<p>For example, most untrusted 'nobody'-type users do not have a home directory. So any modules that are used in a CGI application that at some level of recursion use your code, will result in calls to File::HomeDir returning undef, even for a basic <b>home()</b> call.</p> <h3>my_home</h3>
<p>The &quot;my_home&quot; method takes no arguments and returns the main home/profile directory for the current user.</p>
<p>If the distinction is important to you, the term &quot;current&quot; refers to the real user, and not the effective user.</p>
<p>This is also the case for all of the other &quot;my&quot; methods.</p>
<p>Returns the directory path as a string, &quot;undef&quot; if the current user does not have a home directory, or dies on error.</p> <h3>my_desktop</h3>
<p>The &quot;my_desktop&quot; method takes no arguments and returns the &quot;desktop&quot; directory for the current user.</p>
<p>Due to the diversity and complexity of implementations required to deal with implementing the required functionality fully and completely, the &quot;my_desktop&quot; method may or may not be implemented on each platform.</p>
<p>That said, I am extremely interested in code to implement &quot;my_desktop&quot; on Unix, as long as it is capable of dealing (as the Windows implementation does) with internationalization. It should also avoid false positive results by making sure it only returns the appropriate directories for the appropriate platforms.</p>
<p>Returns the directory path as a string, &quot;undef&quot; if the current user does not have a desktop directory, or dies on error.</p> <h3>my_documents</h3>
<p>The &quot;my_documents&quot; method takes no arguments and returns the directory (for the current user) where the user's documents are stored.</p>
<p>Returns the directory path as a string, &quot;undef&quot; if the current user does not have a documents directory, or dies on error.</p> <h3>my_music</h3>
<p>The &quot;my_music&quot; method takes no arguments and returns the directory where the current user's music is stored.</p>
<p>No bias is made to any particular music type or music program, rather the concept of a directory to hold the user's music is made at the level of the underlying operating system or (at least) desktop environment.</p>
<p>Returns the directory path as a string, &quot;undef&quot; if the current user does not have a suitable directory, or dies on error.</p> <h3>my_pictures</h3>
<p>The &quot;my_pictures&quot; method takes no arguments and returns the directory where the current user's pictures are stored.</p>
<p>No bias is made to any particular picture type or picture program, rather the concept of a directory to hold the user's pictures is made at the level of the underlying operating system or (at least) desktop environment.</p>
<p>Returns the directory path as a string, &quot;undef&quot; if the current user does not have a suitable directory, or dies on error.</p> <h3>my_videos</h3>
<p>The &quot;my_videos&quot; method takes no arguments and returns the directory where the current user's videos are stored.</p>
<p>No bias is made to any particular video type or video program, rather the concept of a directory to hold the user's videos is made at the level of the underlying operating system or (at least) desktop environment.</p>
<p>Returns the directory path as a string, &quot;undef&quot; if the current user does not have a suitable directory, or dies on error.</p> <h3>my_data</h3>
<p>The &quot;my_data&quot; method takes no arguments and returns the directory where local applications should store their internal data for the current user.</p>
<p>Generally an application would create a subdirectory such as &quot;.foo&quot;, beneath this directory, and store its data there. By creating your directory this way, you get an accurate result on the maximum number of platforms. But see the documentation about &quot;my_dist_config()&quot; or &quot;my_dist_data()&quot; below.</p>
<p>For example, on Unix you get &quot;~/.foo&quot; and on Win32 you get &quot;~/Local Settings/Application Data/.foo&quot;</p>
<p>Returns the directory path as a string, &quot;undef&quot; if the current user does not have a data directory, or dies on error.</p> <h3>my_dist_config</h3>
<pre>  File::HomeDir-&gt;my_dist_config( $dist [, \%params] );
  
  # For example...
  
  File::HomeDir-&gt;my_dist_config( 'File-HomeDir' );
  File::HomeDir-&gt;my_dist_config( 'File-HomeDir', { create =&gt; 1 } );
</pre>
<p>The &quot;my_dist_config&quot; method takes a distribution name as argument and returns an application-specific directory where they should store their internal configuration.</p>
<p>The base directory will be either &quot;my_config&quot; if the platform supports it, or &quot;my_documents&quot; otherwise. The subdirectory itself will be &quot;BASE/Perl/Dist-Name&quot;. If the base directory is the user's home directory, &quot;my_dist_config&quot; will be in &quot;~/.perl/Dist-Name&quot; (and thus be hidden on all Unixes).</p>
<p>The optional last argument is a hash reference to tweak the method behaviour. The following hash keys are recognized:</p>
<dl> 
<dt>•</dt> 
<dd>create <p>Passing a true value to this key will force the creation of the directory if it doesn't exist (remember that &quot;File::HomeDir&quot;'s policy is to return &quot;undef&quot; if the directory doesn't exist).</p> <p>Defaults to false, meaning no automatic creation of directory.</p> </dd>
</dl> <h3>my_dist_data</h3>
<pre>  File::HomeDir-&gt;my_dist_data( $dist [, \%params] );
  
  # For example...
  
  File::HomeDir-&gt;my_dist_data( 'File-HomeDir' );
  File::HomeDir-&gt;my_dist_data( 'File-HomeDir', { create =&gt; 1 } );
</pre>
<p>The &quot;my_dist_data&quot; method takes a distribution name as argument and returns an application-specific directory where they should store their internal data.</p>
<p>This directory will be of course a subdirectory of &quot;my_data&quot;. Platforms supporting data-specific directories will use &quot;DATA_DIR/perl/dist/Dist-Name&quot; following the common &quot;DATA/vendor/application&quot; pattern. If the &quot;my_data&quot; directory is the user's home directory, &quot;my_dist_data&quot; will be in &quot;~/.perl/dist/Dist-Name&quot; (and thus be hidden on all Unixes).</p>
<p>The optional last argument is a hash reference to tweak the method behaviour. The following hash keys are recognized:</p>
<dl> 
<dt>•</dt> 
<dd>create <p>Passing a true value to this key will force the creation of the directory if it doesn't exist (remember that &quot;File::HomeDir&quot;'s policy is to return &quot;undef&quot; if the directory doesn't exist).</p> <p>Defaults to false, meaning no automatic creation of directory.</p> </dd>
</dl> <h3>users_home</h3>
<pre>  $home = File::HomeDir-&gt;users_home('foo');
</pre>
<p>The &quot;users_home&quot; method takes a single parameter and is used to locate the parent home/profile directory for an identified user on the system.</p>
<p>While most of the time this identifier would be some form of user name, it is permitted to vary per-platform to support user ids or UUIDs as applicable for that platform.</p>
<p>Returns the directory path as a string, &quot;undef&quot; if that user does not have a home directory, or dies on error.</p> <h3>users_documents</h3>
<pre>  $docs = File::HomeDir-&gt;users_documents('foo');
</pre>
<p>Returns the directory path as a string, &quot;undef&quot; if that user does not have a documents directory, or dies on error.</p> <h3>users_data</h3>
<pre>  $data = File::HomeDir-&gt;users_data('foo');
</pre>
<p>Returns the directory path as a string, &quot;undef&quot; if that user does not have a data directory, or dies on error.</p> <h3>users_desktop</h3>
<pre>  $docs = File::HomeDir-&gt;users_desktop('foo');
</pre>
<p>Returns the directory path as a string, &quot;undef&quot; if that user does not have a desktop directory, or dies on error.</p> <h3>users_music</h3>
<pre>  $docs = File::HomeDir-&gt;users_music('foo');
</pre>
<p>Returns the directory path as a string, &quot;undef&quot; if that user does not have a music directory, or dies on error.</p> <h3>users_pictures</h3>
<pre>  $docs = File::HomeDir-&gt;users_pictures('foo');
</pre>
<p>Returns the directory path as a string, &quot;undef&quot; if that user does not have a pictures directory, or dies on error.</p> <h3>users_videos</h3>
<pre>  $docs = File::HomeDir-&gt;users_videos('foo');
</pre>
<p>Returns the directory path as a string, &quot;undef&quot; if that user does not have a videos directory, or dies on error.</p> <h2>FUNCTIONS</h2> <h3>home</h3>
<pre>  use File::HomeDir;
  $home = home();
  $home = home('foo');
  $home = File::HomeDir::home();
  $home = File::HomeDir::home('foo');
</pre>
<p>The &quot;home&quot; function is exported by default and is provided for compatibility with legacy applications. In new applications, you should use the newer method-based interface above.</p>
<p>Returns the directory path to a named user's home/profile directory.</p>
<p>If provided no parameter, returns the directory path to the current user's home/profile directory.</p> <h2>TO DO</h2>
<ul> <li>Add more granularity to Unix, and add support to VMS and other esoteric platforms, so we can consider going core.</li> <li>Add consistent support for users_* methods</li>
</ul> <h2>SUPPORT</h2>
<p>This module is stored in an Open Repository at the following address.</p>
<p>&lt;http://svn.ali.as/cpan/trunk/File-HomeDir&gt;</p>
<p>Write access to the repository is made available automatically to any published CPAN author, and to most other volunteers on request.</p>
<p>If you are able to submit your bug report in the form of new (failing) unit tests, or can apply your fix directly instead of submitting a patch, you are <b>strongly</b> encouraged to do so as the author currently maintains over 100 modules and it can take some time to deal with non-Critical bug reports or patches.</p>
<p>This will guarantee that your issue will be addressed in the next release of the module.</p>
<p>If you cannot provide a direct test or fix, or don't have time to do so, then regular bug reports are still accepted and appreciated via the CPAN bug tracker.</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=File-HomeDir&gt;</p>
<p>For other issues, for commercial enhancement or support, or to have your write access enabled for the repository, contact the author at the email address above.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The biggest acknowledgement goes to Chris Nandor, who wielded his legendary Mac-fu and turned my initial fairly ordinary Darwin implementation into something that actually worked properly everywhere, and then donated a Mac OS X license to allow it to be maintained properly.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Sean M. Burke &lt;sburke@cpan.org&gt;</p>
<p>Chris Nandor &lt;cnandor@cpan.org&gt;</p>
<p>Stephen Steneker &lt;stennie@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>File::ShareDir, File::HomeDir::Win32 (legacy)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2012 Adam Kennedy.</p>
<p>Copyright 2017 - 2020 Jens Rehsack</p>
<p>Some parts copyright 2000 Sean M. Burke.</p>
<p>Some parts copyright 2006 Chris Nandor.</p>
<p>Some parts copyright 2006 Stephen Steneker.</p>
<p>Some parts copyright 2009-2011 Jérôme Quelin.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
