---

title: "ikiwiki(1)"
name: "ikiwiki"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ikiwiki/"
description: "ikiwiki – a wiki compiler"
---

<p>ikiwiki – a wiki compiler</p> <h2>SYNOPSIS</h2>
<p>ikiwiki [options] source destination</p><p>ikiwiki --setup setupfile [options]</p><h2>DESCRIPTION</h2>
<p>ikiwiki is a wiki compiler. It builds static HTML pages for a wiki, from source in the ikiwiki/Markdown language (or others), and writes it out to destination.</p>
<p>Note that most options can be shortened to single letters, boolean flags such as --verbose can be negated with --no-verbose, and options such as --verbose can also be spelled like -verbose.</p> <h2>MODE OPTIONS</h2>
<p>These options control the mode that ikiwiki operates in.</p>
<dl> 
<dt>--refresh</dt> 
<dd>Refresh the wiki, updating any changed pages. This is the default behavior if no other mode action is specified (but note that --setup is a mode action, and has different default behavior).</dd> 
<dt>--rebuild</dt> 
<dd>Force a rebuild of all pages.</dd> 
<dt>--setup setupfile</dt> 
<dd>Load options from the given setup file. If no other mode action is specified, generate wrappers and rebuild the wiki, as if --rebuild --wrappers were used. If you only want to build any changed pages, you can use --refresh with --setup.</dd> 
<dt>--changesetup setupfile</dt> 
<dd>Reads the setup file, adds any configuration changes specified by other options, and writes the new configuration back to the setup file. Also updates any configured wrappers. In this mode, the wiki is not fully rebuilt, unless you also add --rebuild.</dd> 
 
<dd>Example, to enable some plugins:</dd> 
 
<dd>ikiwiki --changesetup ~/ikiwiki.setup --plugin goodstuff --plugin calendar</dd> 
<dt>--dumpsetup setupfile</dt> 
<dd>Causes ikiwiki to write to the specified setup file, dumping out its current configuration.</dd> 
<dt>--wrappers</dt> 
<dd>If used with --setup --refresh, this makes it also update any configured wrappers.</dd> 
<dt>--clean</dt> 
<dd>This makes ikiwiki clean up by removing any files it generated in the destination directory, as well as any configured wrappers, and the .ikiwiki state directory. This is mostly useful if you're running ikiwiki in a Makefile to build documentation and want a corresponding clean target.</dd> 
<dt>--cgi</dt> 
<dd>Enable CGI mode. In cgi mode ikiwiki runs as a cgi script, and supports editing pages, signing in, and registration.</dd> 
 
<dd>To use ikiwiki as a CGI program you need to use --wrapper or --setup to generate a wrapper. The wrapper will generally need to run suid 6755 to the user who owns the source and destination directories.</dd> 
<dt>--wrapper [file]</dt> 
<dd>Generate a wrapper binary that is hardcoded to do action specified by the other options, using the specified input files and destination directory. The filename to use for the wrapper is optional.</dd> 
 
<dd>The wrapper is designed to be safely made suid and be run by untrusted users, as a post-commit hook, or as a CGI.</dd> 
 
<dd>Note that the generated wrapper will ignore all command line parameters.</dd> 
<dt>--aggregate</dt> 
<dd>If the plugins/aggregate plugin is enabled, this makes ikiwiki poll configured feeds and save new posts to the srcdir.</dd> 
 
<dd>Note that to rebuild previously aggregated posts, use the --rebuild option along with this one. --rebuild will also force feeds to be polled even if they were polled recently.</dd> 
<dt>--render file</dt> 
<dd>Renders a single file, outputting the resulting html. Does not save state, so this cannot be used for building whole wikis, but it is useful for previewing an edited file at the command line. Generally used in conjunction with --setup to load in a wiki's setup:</dd> 
 
<dd>ikiwiki --setup ~/ikiwiki.setup --render foo.mdwn</dd> 
<dt>--post-commit</dt> 
<dd>Run in post-commit mode, the same as if called by a post-commit hook. This is probably only useful when using ikiwiki with a web server on one host and a repository on another, to allow the repository's real post-commit hook to ssh to the web server host and manually run ikiwiki to update the web site.</dd> 
<dt>--version</dt> 
<dd>Print ikiwiki's version number.</dd>
</dl> <h2>CONFIG OPTIONS</h2>
<p>These options configure the wiki. Note that plugins can add additional configuration options of their own. All of these options and more besides can also be configured using a setup file.</p>
<dl> 
<dt>--wikiname name</dt> 
<dd>The name of the wiki, default is &quot;wiki&quot;.</dd> 
<dt>--templatedir dir</dt> 
<dd>Specify the directory that templates are stored in. Default is /usr/share/ikiwiki/templates, or another location as configured at build time. If the templatedir is changed, missing templates will still be searched for in the default location as a fallback. Templates can also be placed in the &quot;templates/&quot; subdirectory of the srcdir.</dd> 
 
<dd>Note that if you choose to copy and modify ikiwiki's templates, you will need to be careful to keep them up to date when upgrading to new versions of ikiwiki. Old versions of templates do not always work with new ikiwiki versions.</dd> 
<dt>--underlaydir dir</dt> 
<dd>Specify the directory that is used to underlay the source directory. Source files will be taken from here unless overridden by a file in the source directory. Default is /usr/share/ikiwiki/basewiki or another location as configured at build time.</dd> 
<dt>--wrappermode mode</dt> 
<dd>Specify a mode to chmod the wrapper to after creating it.</dd> 
<dt>--wrappergroup group</dt> 
<dd>Specify what unix group the wrapper should be owned by. This can be useful if the wrapper needs to be owned by a group other than the default. For example, if a project has a repository with multiple committers with access controlled by a group, it makes sense for the ikiwiki wrappers to run setgid to that group.</dd> 
<dt>--rcs=svn|git|.., --no-rcs</dt> 
<dd>Enable or disable use of a revision_control_system.</dd> 
 
<dd>The source directory will be assumed to be a working copy, or clone, or whatever the revision control system you select uses.</dd> 
 
<dd>In CGI mode, with a revision control system enabled, pages edited via the web will be committed.</dd> 
 
<dd>No revision control is enabled by default.</dd> 
<dt>--svnrepo /svn/wiki</dt> 
<dd>Specify the location of the svn repository for the wiki.</dd> 
<dt>--svnpath trunk</dt> 
<dd>Specify the path inside your svn repository where the wiki is located. This defaults to trunk; change it if your wiki is at some other path inside the repository. If your wiki is rooted at the top of the repository, set svnpath to &quot;&quot;.</dd> 
<dt>--rss, --norss</dt> 
<dd>If rss is set, ikiwiki will default to generating RSS feeds for pages that inline a blog.</dd> 
<dt>--allowrss</dt> 
<dd>If allowrss is set, and rss is not set, ikiwiki will not default to generating RSS feeds, but setting rss=yes in the inline directive can override this default and generate a feed.</dd> 
<dt>--atom, --noatom</dt> 
<dd>If atom is set, ikiwiki will default to generating Atom feeds for pages that inline a blog.</dd> 
<dt>--allowatom</dt> 
<dd>If allowatom is set, and rss is not set, ikiwiki will not default to generating Atom feeds, but setting atom=yes in the inline directive can override this default and generate a feed.</dd> 
<dt>--pingurl URL</dt> 
<dd>Set this to the URL of an XML-RPC service to ping when an RSS feed is updated. For example, to ping Technorati, use the URL http://rpc.technorati.com/rpc/ping</dd> 
 
<dd>This parameter can be specified multiple times to specify more than one URL to ping.</dd> 
<dt>--url URL</dt> 
<dd>Specifies the URL to the wiki. This is a required parameter in CGI mode.</dd> 
<dt>--cgiurl http://example.org/ikiwiki.cgi</dt> 
<dd>Specifies the URL to the ikiwiki CGI script wrapper. Required when building the wiki for links to the cgi script to be generated.</dd> 
<dt>--historyurl URL</dt> 
<dd>Specifies the URL to link to for page history browsing. In the URL, &quot;[[file]]&quot; is replaced with the file to browse. It's common to use ViewVC for this.</dd> 
<dt>--adminemail you@example.org</dt> 
<dd>Specifies the email address that ikiwiki should use for sending email.</dd> 
<dt>--diffurl URL</dt> 
<dd>Specifies the URL to link to for a diff of changes to a page. In the URL, &quot;[[file]]&quot; is replaced with the file to browse, &quot;[[r1]]&quot; is the old revision of the page, and &quot;[[r2]]&quot; is the new revision. It's common to use ViewVC for this.</dd> 
<dt>--exclude regexp</dt> 
<dd>Specifies a rexexp of source files to exclude from processing. May be specified multiple times to add to exclude list.</dd> 
<dt>--include regexp</dt> 
<dd>Specifies a rexexp of source files, that would normally be excluded, but that you wish to include in processing. May be specified multiple times to add to include list.</dd> 
<dt>--adminuser name</dt> 
<dd>Specifies a username of a user (or, if openid is enabled, an openid) who has the powers of a wiki admin. Currently allows locking of any page, and banning users, as well as powers granted by enabled plugins (such as [[moderating comments|plugins/moderatedcomments]] and plugins/websetup. May be specified multiple times for multiple admins.</dd> 
 
<dd>For an openid user specify the full URL of the login, including &quot;http://&quot;.</dd> 
<dt>--plugin name</dt> 
<dd>Enables the use of the specified plugin in the wiki. Note that plugin names are case sensitive.</dd> 
<dt>--disable-plugin name</dt> 
<dd>Disables use of a plugin. For example &quot;--disable-plugin htmlscrubber&quot; to do away with HTML sanitization.</dd> 
<dt>--libdir directory</dt> 
<dd>Makes ikiwiki look in the specified directory first, before the regular locations when loading library files and plugins. For example, if you set libdir to &quot;/home/you/.ikiwiki/&quot;, you can install a foo.pm plugin as &quot;/home/you/.ikiwiki/IkiWiki/Plugin/foo.pm&quot;.</dd> 
<dt>--discussion, --no-discussion</dt> 
<dd>Enables or disables &quot;Discussion&quot; links from being added to the header of every page. The links are enabled by default.</dd> 
<dt>--numbacklinks n</dt> 
<dd>Controls how many backlinks should be displayed at the bottom of a page. Excess backlinks will be hidden in a popup. Default is 10. Set to 0 to disable this feature.</dd> 
<dt>--userdir subdir</dt> 
<dd>Optionally, allows links to users of the wiki to link to pages inside a subdirectory of the wiki. The default is to link to pages in the toplevel directory of the wiki.</dd> 
<dt>--htmlext html</dt> 
<dd>Configures the extension used for generated html files. Default is &quot;html&quot;.</dd> 
<dt>--timeformat format</dt> 
<dd>Specify how to display the time or date. The format string is passed to the <a href="/docs/linux/man/3-strftime/">strftime</a>(3) function.</dd> 
<dt>--verbose, --no-verbose</dt> 
<dd>Be verbose about what is being done.</dd> 
<dt>--syslog, --no-syslog</dt> 
<dd>Log to <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</dd> 
<dt>--usedirs, --no-usedirs</dt> 
<dd>Toggle creating output files named page/index.html (default) instead of page.html.</dd> 
<dt>--prefix-directives, --no-prefix-directives</dt> 
<dd>Toggle new '!'-prefixed syntax for preprocessor directives. ikiwiki currently defaults to --prefix-directives.</dd> 
<dt>--w3mmode, --no-w3mmode</dt> 
<dd>Enable w3mmode, which allows w3m to use ikiwiki as a local CGI script, without a web server.</dd> 
<dt>--sslcookie</dt> 
<dd>Only send cookies over an SSL connection. This should prevent them being intercepted. If you enable this option then you must run at least the CGI portion of ikiwiki over SSL.</dd> 
<dt>--gettime, --no-gettime</dt> 
<dd>Extract creation and modification times for each new page from the the revision control's log. This is done automatically when building a wiki for the first time, so you normally do not need to use this option.</dd> 
<dt>--set var=value</dt> 
<dd>This allows setting an arbitrary configuration variable, the same as if it were set via a setup file. Since most commonly used options can be configured using command-line switches, you will rarely need to use this.</dd> 
<dt>--set-yaml var=value</dt> 
<dd>This is like --set, but it allows setting configuration variables that use complex data structures, by passing in a YAML document.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>ikiwiki --setup my.setup</dt> 
 
 
<dd>Completely (re)build the wiki using the specified setup file.</dd> 
<dt>ikiwiki --setup my.setup --refresh</dt> 
<dd>Refresh the wiki, using settings from my.setup, and avoid rebuilding any pages that have not changed. This is faster.</dd> 
<dt>ikiwiki --setup my.setup --refresh --wrappers</dt> 
<dd>Refresh the wiki, including regenerating all wrapper programs, but do not rebuild all pages. Useful if you have changed something in the setup file that does not need a full wiki rebuild to update all pages, but that you want to immediately take effect.</dd> 
<dt>ikiwiki --rebuild srcdir destdir</dt> 
<dd>Use srcdir as source and build HTML in destdir, without using a setup file.</dd> 
<dt>ikiwiki srcdir destdir</dt> 
<dd>Use srcdir as source to update changed pages' HTML in destdir, without using a setup file.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>CC</dt> 
 
 
<dd>This controls what C compiler is used to build wrappers. Default is 'cc'.</dd> 
<dt>CFLAGS</dt> 
<dd>This can be used to pass options to the C compiler when building wrappers.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><a href="/docs/linux/man/8-ikiwiki-mass-rebuild/">ikiwiki-mass-rebuild</a>(8)</dt> 
 
<dt><a href="/docs/linux/man/1-ikiwiki-update-wikilist/">ikiwiki-update-wikilist</a>(1)</dt> 
 
<dt><a href="/docs/linux/man/1-ikiwiki-transition/">ikiwiki-transition</a>(1)</dt> 

</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@ikiwiki.info&gt;</p>
