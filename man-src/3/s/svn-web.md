---
title: "SVN::Web(3)"
name: "svn-web"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web/"
description: "SVN::Web – Subversion repository web frontend"
---

<p>SVN::Web – Subversion repository web frontend</p> <h2>SYNOPSIS</h2>
<p>If you are upgrading an existing SVN::Web installation then please see UPDATING.pod. Installing new SVN::Web versions without making sure the configuration file, templates, and localisations are properly updated and merged will likely break your current installation.</p><p>To get started with SVN::Web.</p><dl> 
<dt>1.</dt> 
<dd>Create a directory for SVN::Web's configuration files, templates, stylesheets, and other data.  <pre>  mkdir svnweb
    </pre> </dd> 
<dt>2.</dt> 
<dd>Run &quot;svnweb-install&quot; in this directory to configure the environment.  <pre>  cd svnweb
  svnweb-install
    </pre> </dd> 
<dt>3.</dt> 
<dd>Edit the file <i>config.yaml</i> that's been created, and add the following two lines:  <pre>  repos:
    test: 'file:///path/to/repo'
    </pre> <p>&quot;file:///path/to/repo&quot; should be the URL for an existing Subversion repository.</p> </dd> 
<dt>4.</dt> 
<dd>Either configure your web server (see &quot;WEB SERVERS&quot;) to use SVN::Web, or run with &quot;plackup&quot; to start a simple web server for testing.  <pre>  plackup -Ilib/ ./SVN-Web.psgi
    </pre> </dd> 
<dt>5.</dt> 
<dd>Point your web browser at the correct URL to browse your repository. If you've run &quot;plackup&quot; then this is &lt;http://localhost:5000/&gt;.</dd>
</dl><p>See &lt;https://github.com/djzort/SVN-Web&gt; for the SVN::Web source code.</p><h2>DESCRIPTION</h2>
<p>SVN::Web provides a web interface to subversion repositories. It's features include:</p>
<ul> <li>Viewing multiple Subversion repositories. SVN::Web is a full Subversion client, so you can access repositories on the local disk (with the &quot;file:///&quot; scheme) or that are remotely accessible using the &quot;http://&quot; and &quot;svn://&quot; schemes.</li> <li>Browsing every revision of the repository.</li> <li>Viewing the contents of files in the repository at any revision.</li> <li>Viewing diffs of arbitrary revisions of any file. Diffs can be viewed as plain unified diffs, or HTML diffs that use colour to more easily show what's changed.</li> <li>Viewing the revision log of files and directories, see what was changed when, by who.</li> <li>Viewing the blame/annotation details of any file.</li> <li>Generating RSS feeds of commits, down to the granularity of individual files. The RSS feeds are auto-discoverable in modern web browsers.</li> <li>Viewing everything that was changed in a revision, and step through revisions one at a time, viewing the history of the repository.</li> <li>Viewing the interface in a number of different languages. SVN::Web's interface is fully templated and localised, allowing you to change the look-and-feel without writing any code; all strings in the interface are stored in a separate file, to make localising to different languages easier.</li> <li>Rich log message linking. You can configure SVN::Web to recognise patterns in your log messages and automatically generate links to other web based systems. For example, if your log messages often refer to tickets in your request tracking system:  <pre>  Reported in: t#1234
    </pre> <p>then SVN::Web can turn &quot;t#1234&quot; in to a link to that ticket. SVN::Web can also be configured to recognise e-mail addresses, URLs, and anything else you wish to make clickable.</p> </li> <li>Caching. Internally, SVN::Web caches most of the data it gets from the repository, helping to speed up repeated visits to the same page, and reducing the impact on your repository server.</li> <li>As SVK repositories are also Subversion repositories, you can do all of the above with those too.</li>
</ul>
<p>Additional actions can easily be added to the base set supported by the core of SVN::Web.</p> <h2>CONFIGURATION</h2>
<p>Various aspects of SVN::Web's behaviour can be controlled through the configuration file <i>config.yaml</i>. See the &quot;YAML&quot; documentation for information about writing YAML format files.</p> <h3>Version number</h3>
<p>SVN::Web's configuration file must contain a version number. If this number is missing, or does not match the version number of the version of SVN::Web that is being used then a fatal error will occur.</p>

<pre>  version: 0.53
</pre> <h3>Repositories</h3>
<p><i>Local and remote repositories</i></p>
<p>SVN::Web can show information from one or more Subversion repositories. These repositories do not have to be located on the same server.</p>
<p>Repositories are specified as a hash items under the &quot;repos&quot; key. Each key is the repository name (defined by you), the value is the repository's URL.</p>
<p>The three types of repository are specified like so.</p>

<pre>  repos:
    my_local_repo: 'file:///path/to/local/repo'
    my_http_repo: 'http://hostname/path'
    my_svn_repo: 'svn://hostname/path'
</pre>
<p>You may list as many repositories as you need.</p>
<p>For backwards compatibility, if a repository URL is specified without a scheme, and starts with a &quot;/&quot; then the &quot;file:///&quot; scheme is assumed. So</p>

<pre>  repos:
    my_local_repo: /path/to/local/repo
</pre>
<p>is also valid.</p>
<p><i>Local repositories under a single root</i></p>
<p>If you have multiple repositories that are all under a single parent directory then use &quot;reposparent&quot;.</p>

<pre>  reposparent: '/path/to/parent/directory'
</pre>
<p>If you set &quot;reposparent&quot; then you can selectively block certain repositories from being browseable by specifying the &quot;block&quot; setting.</p>

<pre>  block:
    - 'first_subdir_to_block'
    - 'second_subdir_to_block'
</pre>
<p>&quot;repos&quot; and &quot;reposparent&quot; are mutually exclusive.</p> <h3>Templates</h3>
<p>SVN::Web's output is entirely template driven. SVN::Web ships with a number of different template styles, installed in to the <i>templates/</i> subdirectory of wherever you ran &quot;svnweb-install&quot;.</p>
<p>The default templates are installed in <i>templates/trac</i>. These implement a look and feel similar to the Trac (&lt;http://www.edgewall.com/trac/&gt;) output.</p>
<p>To change to another set, use the &quot;templatedirs&quot; configuration directive.</p>
<p>For example, to use a set of templates that implement a much plainer look and feel:</p>

<pre>  templatedirs:
    - 'template/plain'
</pre>
<p>Alternatively, if you have your own templates elsewhere you can specify a full path to the templates.</p>

<pre>  templatedirs:
    - '/full/path/to/template/directory'
</pre>
<p>You can specify more than one directory in this list, and templates will be searched for in each directory in turn. This makes it possible for actions that are not part of the core SVN::Web to ship their own templates, and for you to override specific templates of your choice.</p>
<p>For example, if an action is using a template called &quot;view&quot;, and &quot;templatedirs&quot; is configured like so:</p>

<pre>  templatedirs:
    - '/my/local/templates'
    - '/templates/that/ship/with/svn-web'
</pre>
<p>then <i>/my/local/templates/view</i> will first by checked. If it exists the search terminates and it's used. If it does not exist then the search continues in <i>/templates/that/ship/with/svn-web</i>.</p>
<p>For more information about writing your own templates see &quot;ACTIONS, SUBCLASSES, AND URLS&quot;.</p> <h3>Languages</h3>
<p>SVN::Web's interface is fully localised and ships with a number of translations. The default web interface allows the user to choose from the available localisations at will, and the user's choice is saved in a cookie.</p>
<p><i>Localisation directories</i></p>
<p>SVN::Web's localisation information is stored in files with names that take the form <i>&quot;language&quot;</i><i>.po</i>. SVN::Web ships with a number of localisations that are automatically installed with SVN::Web.</p>
<p>You can configure SVN::Web to search in additional directories for localisation files. There are typically three reasons for this.</p>
<dl> 
<dt>1.</dt> 
<dd>You wish to add support for a new language, and have placed your localisation files in a different directory.</dd> 
<dt>2.</dt> 
<dd>You wish to change the localisation for a language that SVN::Web already supports, and don't wish to overwrite the localisation file that SVN::Web ships with.</dd> 
<dt>3.</dt> 
<dd>You have installed a third party SVN::Web::action, and this action includes its own localisation files stored in a different directory.</dd>
</dl>
<p>Use the &quot;language_dirs&quot; configuration to specify all the <i>additional</i> directories that SVN::Web should search. For example:</p>

<pre>  language_dirs:
    - /path/to/my/local/translation
    - /path/to/third/party/action/localisation
</pre>
<p>If files in more than one directory contain the same localisation key for the same language then the file in the directory that is listed <i>last</i> in this directive will be used.</p>
<p><i>Available languages</i></p>
<p>&quot;languages&quot; specifies the localisations that are considered <i>available</i>. This is a hash. The keys are the basenames of available localisation files, the values are the language name as it should appear in the interface. &quot;svnweb-install&quot; will have set this to a default value.</p>
<p>To find the available localisation files look in the <i>po/</i> directory that was created in the directory in which you ran &quot;svnweb-install&quot;, and in the directories listed in the &quot;language_dirs&quot; directive (if any).</p>
<p>For example, the default (as of SVN::Web 0.48) is:</p>

<pre>  languages:
    en: English
    fr: Fran&amp;ccedil;ais
    zh_cn: Chinese (Simplified)
    zh_tw: Chinese (Traditional)
</pre>
<p><i>Default language</i></p>
<p>&quot;default_language&quot;, specifies the language to use if the user has not selected one. The value for this option should be one of the keys defined in &quot;languages&quot;. For example;</p>

<pre>  default_language: fr
</pre> <h3>Data cache</h3>
<p>SVN::Web can use any module implementing the Cache::Cache interface to cache the data it retrieves from the repository. Since this data does not normally change this reduces the time it takes SVN::Web to generate results.</p>
<p>This cache is <b>not</b> enabled by default.</p>
<p>To enable the cache you must specify a class that implements a Cache::Cache interface. Cache::SizeAwareFileCache is a good choice.</p>

<pre>  cache:
    class: Cache::SizeAwareFileCache
</pre>
<p>The class' constructor may take various options. Specify those under the &quot;opts&quot; key.</p>
<p>For example, Cache::SizeAwareFileCache supports (among others) options called &quot;max_size&quot;, &quot;cache_root&quot;, and &quot;directory_umask&quot;. These could be configured like so:</p>

<pre>  # Use the SizeAwareFileCache.  Place it under /var/tmp instead of
  # the default (/tmp), use a custom umask, and limit the cache size to
  # 1MB
  cache:
    class: Cache::SizeAwareFileCache
    opts:
      max_size: 1000000
      cache_root: /var/tmp/svn-web-cache
      directory_umask: 077
</pre>
<p><b>Note:</b> The &quot;namespace&quot; option, if specified, is ignored, and is always set to the name of the repository being accessed.</p> <h3>Template cache</h3>
<p>Template Toolkit can cache the results of template processing to make future processing faster.</p>
<p>By default the cache is not enabled. Use &quot;tt_compile_dir&quot; to enable it. Set this directive to the name of a directory where the UID that SVN::Web is being run as can create files.</p>
<p>For example:</p>

<pre>   tt_compile_dir: /var/tmp/tt-cache
</pre>
<p>A literal &quot;.&quot; and the UID of the process running SVN::Web will be appended to this string to generate the final directory name. For example, if SVN::Web is being run under UID 80 then the final directory name is <i>/var/tmp/tt-cache.80</i>. Since the cached templates are always created with mode 0600 this ensures that different users running SVN::Web can not overwrite one another's cached templates.</p>
<p>This directive has no default value. If it is not defined then no caching will take place.</p> <h3>Log message filters</h3>
<p>Many of the templates shipped with SVN::Web include log messages from the repository. It's likely that these log messages contain e-mail addresses, links to other web sites, and other rich information.</p>
<p>The Template::Toolkit makes it possible to filter these messages through one or more plugins and/or filters that can recognise these and insert additional markup to make them active.</p>
<p>In SVN::Web this is accomplished using a Template::Toolkit MACRO called &quot;log_msg&quot;. The <i>trac</i> templates define this in a template called <i>_log_msg</i>, which is included in the relevant templates by this line:</p>

<pre>  [% PROCESS _log_msg %]
</pre>
<p>You may redefine this macro yourself to filter log messages through additional plugins depending on your requirements. As a MACRO this also has access to the template's variables, allowing you to easily specify different filters depending on the values of different variables (perhaps per-repository, or per-author filtering). See the <i>_log_msg</i> template included with this distribution for more details.</p> <h3>Time and date formatting</h3>
<p>There are a number of places in the web interface where SVN::Web will display a timestamp from Subversion.</p>
<p>Internally, Subversion stores times in UTC. You may wish to show them in your local timezone (or some other timezone). You may also wish to change the formatting of the timestamp.</p>
<p>To do this use the &quot;timezone&quot; and &quot;timedate_format&quot; configuration options.</p>
<p>&quot;timezone&quot; takes one of three settings.</p>
<dl> 
<dt>1.</dt> 
<dd>If not set, or set to the empty string, SVN::Web will show all times in UTC. This is the default behaviour.</dd> 
<dt>2.</dt> 
<dd>If set to the string &quot;local&quot; then SVN::Web will adjust all timestamps to the web server's local timezone (which may not be the same timezone as the server that hosts the repository).</dd> 
<dt>3.</dt> 
<dd>If set to a timezone name, such as &quot;BST&quot; or &quot;EST&quot;, then SVN::Web will adjust all timestamps to that timezone.</dd>
</dl>
<p>When displaying timestamps SVN::Web uses the POSIX strftime() function. You can change the format string that is provided, thereby changing how the timestamp is formatted. Use the &quot;timedate_format&quot; configuration directive for this.</p>
<p>The default value is:</p>

<pre>  timedate_format: '%Y/%m/%d %H:%M:%S'
</pre>
<p>Using this format, a quarter past one in the afternoon on the 15th of May 2006 would appear as:</p>

<pre>  2006/05/15 13:15:00
</pre>
<p>If instead that was:</p>

<pre>  timedate_format: '%a. %b %d, %l:%M%p'
</pre>
<p>then the same timestamp would appear as:</p>

<pre>  Mon. May 15, 1:15pm
</pre>
<p>Note that <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) on different operating systems supports different format specifiers, so consult your system's <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) manual page to see which specifiers are available.</p> <h3>Actions, action classes, and action options</h3>
<p>Each action that SVN::Web can carry out is implemented as a class (see &quot;ACTIONS, SUBCLASSES, AND URLS&quot; for more). You can specify your own class for a particular action. This lets you implement your own actions, or override the behaviour of existing actions.</p>
<p>The complete list of actions is listed in the &quot;actions&quot; configuration directive.</p>
<p>If you delete items from this list then the corresponding action becomes unavailable. For example, if you would like to prevent people from retrieving an RSS feed of changes, just delete the &quot;- rss&quot; entry from the list.</p>
<p>To provide your own behaviour for standard actions just specify a different value for the &quot;class&quot; key. For example, to specify your own class that implements the &quot;view&quot; action;</p>

<pre>  actions:
    ...
    view:
      class: My::View::Class
    ...
</pre>
<p>If you wish to implement your own action, give the action a name, add it to the &quot;actions&quot; list, and then specify the class that carries out the action.</p>
<p>For example, SVN::Web currently provides no action that generates ATOM feeds. If you implement this, you would write:</p>

<pre>  actions:
    ...
    atom:
      class: My::Class::That::Implements::Atom
    ...
</pre>
<p>Please feel free to submit any classes that implement additional functionality back to the maintainers, so that they can be included in the distribution.</p>
<p>Actions may have configurable options specified in <i>config.yaml</i> under the &quot;opts&quot; key. Continuing the &quot;annotate&quot; example, the action may be written to provide basic output by default, but feature a &quot;verbose&quot; flag that you can enable globally. That would be configured like so:</p>

<pre>  actions:
    ...
    annotate:
      class: My::Class::That::Implements::Annotate
      opts:
        verbose: 1
    ...
</pre>
<p>The documentation for each action should explain in more detail how it should be configured. See SVN::Web::action for more information about writing actions.</p>
<p>If an action is listed in &quot;actions&quot; and there is no corresponding &quot;class&quot; directive then SVN::Web takes the action name, converts the first character to uppercase, and then looks for an &quot;SVN::Web::&lt;Action&gt;&quot; package.</p> <h3>Action menu configuration</h3>
<p>In the user interface the &quot;action menu&quot; is a list of actions that are valid in the current context. This menu is built up programmatically from additional metadata about each action included in the config file.</p>
<p>The metadata is written as a hash, with each key corresponding to a particular piece of metadata. The hash is rooted at the &quot;action_menu&quot; key.</p>
<p>A worked example may prove instructive. Here is the default entry for SVN::Web::RSS. This shows all the valid keys under &quot;action_menu&quot;.</p>

<pre>  rss:
    class: SVN::Web::RSS
    action_menu:
      show:
        - file
        - directory
      link_text: (rss)
      head_only: 1
      icon: /css/trac/feed-icon-16x16.png
</pre>
<p>The keys, and their meanings, are:</p>
<dl> 
<dt>show</dt> 
<dd>The contexts in which this action should appear in the action menu. Each SVN::Web action produces a result in a particular context. The valid contexts are:</dd>
</dl> <dl> 
<dt>file</dt> 
<dd>The action is acting on a single file. E.g., SVN::Web::View or SVN::Web::Blame.</dd> 
<dt>directory</dt> 
<dd>The action is acting on a single directory. E.g., SVN::Web::Browse.</dd> 
<dt>revision</dt> 
<dd>The action is acting on a single revision. E.g., SVN::Web::Revision.</dd>
</dl> <p>Valid values are any of the three items above, plus the special value &quot;global&quot;, indicating that the action should always appear in the action menu.</p>
<p>In this example, the &quot;rss&quot; action is available when browsing directories and viewing files. It makes no sense to make the RSS action available when browsing an individual revision, so that is not listed as a valid context.</p> <dl> 
<dt>link_text</dt> 
<dd>The text that should appear in the action menu for this item. This text is passed through the localisation system.</dd> 
<dt>head_only</dt> 
<dd>A boolean that indicates whether the action is always available in the listed contexts, or whether it should only appear when viewing the HEAD revision in a particular context. <p>In this example it makes no sense to clamp the RSS feed to a particular revision, so it is flagged as only being available when looking at the HEAD of a file or directory.</p> </dd> 
<dt>icon</dt> 
<dd>The (relative) path to the icon to use for this menu item (if any).</dd>
</dl>
<p>For comparison, this is the recommended setting for SVN::Web::Checkout.</p>

<pre>  checkout:
    class: SVN::Web::Checkout
    action_menu:
      show:
        - file
      link_text: (checkout)
</pre>
<p>This action is only valid when viewing files -- checking out a directory does not make sense. A file can be checked out at any revision, so &quot;head_only&quot; can be omitted (&quot;head_only: 0&quot; would have the same effect). And there is no icon for this action.</p>
<p>For details of how this information is used see the <i>template/trac/_action_menu</i> template.</p>
<p>The &quot;action_menu&quot; metadata is optional. Some actions might not merit a menu option (e.g., &quot;diff&quot; or &quot;revision&quot;), so those actions should not have &quot;action_menu&quot; metadata.</p> <h3>CGI class</h3>
<p>SVN::Web can use a custom CGI class. By default SVN::Web will use CGI::Fast if it is installed, and fallback to using CGI otherwise.</p>
<p>Of course, if you have your own class that implements the CGI interface you may specify it here too.</p>

<pre>  cgi_class: 'My::CGI::Subclass'
</pre> <h2>ACTIONS, SUBCLASSES, AND URLS</h2>
<p>SVN::Web URLs are broken down in to four components.</p>

<pre>  .../index.cgi/&lt;repo&gt;/&lt;action&gt;/&lt;path&gt;?&lt;arguments&gt;
</pre>
<p>or</p>

<pre>  .../apache-handler/&lt;repo&gt;/&lt;action&gt;/&lt;path&gt;?&lt;arguments&gt;
</pre>
<dl> 
<dt><i>repo</i></dt> 
<dd>The repository the action will be performed on. SVN::Web can be configured to operate on multiple Subversion repositories.</dd> 
<dt><i>action</i></dt> 
<dd>The action that will be run.</dd> 
<dt><i>path</i></dt> 
<dd>The path within the &lt;repository&gt; that the action is performed on.</dd> 
<dt><i>arguments</i></dt> 
<dd>Any arguments that control the behaviour of the <i>action</i>.</dd>
</dl>
<p>Each action is implemented as a Perl module. By convention, each module carries out whatever processing is required by the action, and returns a reference to a hash of data that is used to fill out a &quot;Template::Toolkit&quot; template that displays the action's results.</p>
<p>The standard actions, and the Perl modules that implement them, are:</p>
<dl> 
<dt><i>blame</i>, <i>SVN::Web::Blame</i></dt> 
<dd>Shows the blame (also called annotation) information for a file. On a per line basis it shows the revision in which that line was last changed and the user that committed the change.</dd> 
<dt><i>browse</i>, <i>SVN::Web::Browse</i></dt> 
<dd>Shows the files and directories in a given repository path. This is the default command if no path is specified in the URL.</dd> 
<dt><i>checkout</i>, <i>SVN::Web::Checkout</i></dt> 
<dd>Returns the raw data for the file at a given repository path and revision.</dd> 
<dt><i>diff</i>, <i>SVN::Web::Diff</i></dt> 
<dd>Shows the difference between two revisions of the same file.</dd> 
<dt><i>list</i>, <i>SVN::Web::List</i></dt> 
<dd>Lists the available Subversion repositories. This is the default command if no repository is specified in the URL.</dd> 
<dt><i>log</i>, <i>SVN::Web::Log</i></dt> 
<dd>Shows log information (commit messages) for a given repository path.</dd> 
<dt><i>revision</i>, <i>SVN::Web::Revision</i></dt> 
<dd>Shows information about a specific repository revision.</dd> 
<dt><i>rss</i>, <i>SVN::Web::RSS</i></dt> 
<dd>Generates an RSS feed of changes to the repository path.</dd> 
<dt><i>view</i>, <i>SVN::Web::View</i></dt> 
<dd>Shows the commit message and file contents for a specific repository path and revision.</dd>
</dl>
<p>See the documentation for each of these modules for more information about the data that they provide to each template, and for information about customising the templates used for each module.</p> <h2>WEB SERVERS</h2>
<p>This section explains how to configure some common webservers to run SVN::Web. In all cases, &quot;/path/to/svnweb&quot; in the examples is the directory you ran &quot;svnweb-install&quot; in, and contains <i>config.yaml</i>.</p>
<p>SVN::Web now uses Plack to provide connectivity to the web server. Previously a cgi, stand alone, fastcgi, mod_perl1 and a mod_perl2 interface was provided as part of this software. All of which have been removed and replaced by Plack. In doing so, Plack now will connect SVN::Web to all of the above, plus PSGI, nginx_perl and anything else cooked up in the future.</p>
<p>If you've configured a web server that isn't listed here for SVN::Web, please send in the instructions so they can be included in a future release.</p> <h3>plackup</h3>
<p>&quot;plackups&quot; is a simple web server that can run SVN::Web stand alone, and is included and installed by Plack. It may be all you need to productively use SVN::Web without needing to install a larger server. To use it, run:</p>

<pre>  plackup SVN-Web.psgi
</pre>
<p>See &quot;perldoc plackup&quot; for details about additional options you can use.</p> <h3>Apache as CGI (not recommended)</h3>
<p>See Plack::Handler::CGI</p> <h3>Apache with mod_perl or mod_perl2</h3>
<p>See Plack::Handler::Apache1 or Plack::Handler::Apache2 respectively.</p> <h3>Apache with FastCGI</h3>
<p>See Plack::Handler::FCGI</p> <h3>IIS</h3>
<p>For now this is probably broken.</p> <h2>SEE ALSO</h2>
<p>SVN::Web::action, <b>svnweb-install</b>(1), <b><a href="/docs/linux/man/1-plackup/">plackup</a></b>(1), Plack</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-svn-web@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=SVN-Web&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;</p>
<p>Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;</p>
<p>Dean Hamstead &quot;&lt;dean@fragfest.com.au&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>Copyright 2012 by Dean Hamstead &quot;&lt;dean@fragfest.com.au&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
