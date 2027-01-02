---
title: "App::Info::HTTPD::Apache(3)"
name: "app-info-httpd-apache"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-httpd-apache/"
description: "App::Info::HTTPD::Apache – Information about Apache web server"
---

<p>App::Info::HTTPD::Apache – Information about Apache web server</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::HTTPD::Apache;
  my $apache = App::Info::HTTPD::Apache-&gt;new;
  if ($apache-&gt;installed) {
      print "App name: ", $apache-&gt;name, "\n";
      print "Version:  ", $apache-&gt;version, "\n";
      print "Bin dir:  ", $apache-&gt;bin_dir, "\n";
  } else {
      print "Apache is not installed. :-(\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::HTTPD::Apache supplies information about the Apache web server installed on the local system. It implements all of the methods defined by App::Info::HTTPD. Methods that trigger events will trigger them only the first time they're called (See App::Info for documentation on handling events). To start over (after, say, someone has installed Apache) construct a new App::Info::HTTPD::Apache object to aggregate new meta data.</p>
<p>Some of the methods trigger the same events. This is due to cross-calling of methods or of functions common to methods. However, any one event should be triggered no more than once. For example, although the info event &quot;Executing `httpd -v`&quot; is documented for the methods &quot;name()&quot;, &quot;version()&quot;, &quot;major_version()&quot;, &quot;minor_version()&quot;, and &quot;patch_version()&quot;, rest assured that it will only be triggered once, by whichever of those four methods is called first.</p> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $apache = App::Info::HTTPD::Apache-&gt;new(@params);
</pre>
<p>Returns an App::Info::HTTPD::Apache object. See App::Info for a complete description of argument parameters.</p>
<p>When called, &quot;new()&quot; searches the the directories returned by &quot;search_bin_dirs()&quot; for an executable with a name returned by &quot;search_exe_names()&quot;. If found, the executable (hereafter referred to as <i>httpd</i>, regardless of how it was actually found to be named) will be called by the object methods below to gather the data necessary for each. If <i>httpd</i> cannot be found, then Apache is assumed not to be installed, and each of the object methods will return &quot;undef&quot;.</p>
<p>In addition to the parameters supported by the parent classes, App::Info and App::Info::HTTPD, this class' &quot;new()&quot; method also supports:</p>
<dl> 
<dt>search_conf_names</dt> 
<dd>An array reference of possible names for Apache configuration files. These will be returned by the &quot;search_conf_names()&quot; method before the default names, and may be used by &quot;conf_file()&quot; to search for the configuration file.</dd> 
<dt>search_conf_dirs</dt> 
<dd>An array reference of possible directories in which to search for Apache configuration files. These will be returned by the &quot;search_conf_dirs()&quot; method before the default directories, and may be used by &quot;conf_file()&quot; to search for the configuration file.</dd>
</dl>
<p>As well as these parameters to specify alternate names for Apache executables (other than <i>httpd</i>, which you specify via the &quot;search_exe_names&quot; parameter):</p>
<dl> 
<dt>search_ab_names</dt> 
 
<dt>search_apachectl_names</dt> 
 
<dt>search_apxs_names</dt> 
 
<dt>search_htdigest_names</dt> 
 
<dt>search_htpasswd_names</dt> 
 
<dt>search_logresolve_names</dt> 
 
<dt>search_rotatelogs_names</dt> 

</dl>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for Apache executable</dd> 
<dt>confirm</dt> 
<dd>Path to your httpd executable?</dd> 
<dt>unknown</dt> 
<dd>Path to your httpd executable?</dd>
</dl> <h3>Class Method</h3>
<p><i>key_name</i></p>

<pre>  my $key_name = App::Info::HTTPD::Apache-&gt;key_name;
</pre>
<p>Returns the unique key name that describes this class. The value returned is the string &quot;Apache&quot;.</p> <h3>Object Methods</h3>
<p><i>installed</i></p>

<pre>  print &quot;apache is &quot;, ($apache-&gt;installed ? '' : 'not '),
    &quot;installed.\n&quot;;
</pre>
<p>Returns true if Apache is installed, and false if it is not. App::Info::HTTPD::Apache determines whether Apache is installed based on the presence or absence of the <i>httpd</i> application on the file system, as found when &quot;new()&quot; constructed the object. If Apache does not appear to be installed, then all of the other object methods will return empty values.</p>
<p><i>name</i></p>

<pre>  my $name = $apache-&gt;name;
</pre>
<p>Returns the name of the application. App::Info::HTTPD::Apache parses the name from the system call &quot;`httpd -v`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -v`</dd> 
<dt>error</dt> 
<dd>Failed to find Apache version data with `httpd -v` <p>Failed to parse Apache name and version from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Apache name</dd>
</dl>
<p><i>version</i></p>

<pre>  my $version = $apache-&gt;version;
</pre>
<p>Returns the apache version number. App::Info::HTTPD::Apache parses the version number from the system call &quot;`httpd -v`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -v`</dd> 
<dt>error</dt> 
<dd>Failed to find Apache version data with `httpd -v` <p>Failed to parse Apache name and version from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Apache version number</dd>
</dl>
<p><i>major_version</i></p>

<pre>  my $major_version = $apache-&gt;major_version;
</pre>
<p>Returns the Apache major version number. App::Info::HTTPD::Apache parses the version number from the system call &quot;`httpd --v`&quot;. For example, if &quot;version()&quot; returns &quot;1.3.24&quot;, then this method returns &quot;1&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -v`</dd> 
<dt>error</dt> 
<dd>Failed to find Apache version data with `httpd -v` <p>Failed to parse Apache name and version from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Apache major version number</dd>
</dl>
<p><i>minor_version</i></p>

<pre>  my $minor_version = $apache-&gt;minor_version;
</pre>
<p>Returns the Apache minor version number. App::Info::HTTPD::Apache parses the version number from the system call &quot;`httpd --v`&quot;. For example, if &quot;version()&quot; returns &quot;1.3.24&quot;, then this method returns &quot;3&quot;. See the version method for a list of possible errors.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -v`</dd> 
<dt>error</dt> 
<dd>Failed to find Apache version data with `httpd -v` <p>Failed to parse Apache name and version from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Apache minor version number</dd>
</dl>
<p><i>patch_version</i></p>

<pre>  my $patch_version = $apache-&gt;patch_version;
</pre>
<p>Returns the Apache patch version number. App::Info::HTTPD::Apache parses the version number from the system call &quot;`httpd --v`&quot;. For example, if &quot;version()&quot; returns &quot;1.3.24&quot;, then this method returns &quot;24&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -v`</dd> 
<dt>error</dt> 
<dd>Failed to find Apache version data with `httpd -v` <p>Failed to parse Apache name and version from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Apache patch version number</dd>
</dl>
<p><i>httpd_root</i></p>

<pre>  my $httpd_root = $apache-&gt;httpd_root;
</pre>
<p>Returns the HTTPD root directory path. This path is defined at compile time, and App::Info::HTTPD::Apache parses it from the system call &quot;`httpd -V`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -V`</dd> 
<dt>error</dt> 
<dd>Unable to extract compile settings from `httpd -V` <p>Cannot parse HTTPD root from `httpd -V`</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid HTTPD root</dd>
</dl>
<p><i>magic_number</i></p>

<pre>  my $magic_number = $apache-&gt;magic_number;
</pre>
<p>Returns the &quot;Magic Number&quot; for the Apache installation. This number is defined at compile time, and App::Info::HTTPD::Apache parses it from the system call &quot;`httpd -V`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -V`</dd> 
<dt>error</dt> 
<dd>Unable to extract compile settings from `httpd -V` <p>Cannot parse HTTPD root from `httpd -V`</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid magic number</dd>
</dl>
<p><i>compile_option</i></p>

<pre>  my $compile_option = $apache-&gt;compile_option($option);
</pre>
<p>Returns the value of the Apache compile option $option. The compile option is looked up case-insensitively. All of the Apache compile options are collected from the system call &quot;`httpd -V`&quot;. For compile options that contain a corresponding value (such as &quot;SUEXEC_BIN&quot; or &quot;DEFAULT_PIDLOG&quot;), &quot;compile_option()&quot; returns the value of the option if the option exists. For other options, it returns true (1) if the option was included, and false(&quot;undef&quot;) if it was not. Returns &quot;undef&quot; if Apache is not installed or if the option could not be parsed. See the httpd_root method for a list of possible errors.</p>
<p>See the Apache documentation at &lt;http://httpd.apache.org/docs-project/&gt; to learn about all the possible compile options.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -V`</dd> 
<dt>error</dt> 
<dd>Unable to extract compile settings from `httpd -V` <p>Cannot parse HTTPD root from `httpd -V`</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid option</dd>
</dl>
<p><i>conf_file</i></p>
<p>Returns the full path to the Apache configuration file. &quot;conf_file()&quot; looks for the configuration file in a number of locations and under a number of names. First it tries to use the file specified by the &quot;SERVER_CONFIG_FILE&quot; compile option (as returned by a call to &quot;compile_option()&quot;) -- and if it's a relative file name, it gets appended to the directory returned by &quot;httpd_root()&quot;. If that file isn't found, &quot;conf_file()&quot; then looks for a file with one of the names returned by &quot;search_conf_names()&quot; in the <i>conf</i> subdirectory of the HTTPD root directory. Failing that, it searches for them in each of the directories returned by &quot;search_conf_dirs()&quot; until it finds a match.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for Apache configuration file</dd> 
<dt>error</dt> 
<dd>No Apache config file found</dd> 
<dt>unknown</dt> 
<dd>Location of httpd.conf file?</dd>
</dl>
<p><i>user</i></p>

<pre>  my $user = $apache-&gt;user;
</pre>
<p>Returns the name of the Apache user. This value is collected from the Apache configuration file as returned by &quot;conf_file()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for Apache configuration file <p>Executing `httpd -V`</p> <p>Parsing Apache configuration file</p> </dd> 
<dt>error</dt> 
<dd>No Apache config file found <p>Cannot parse user from file</p> <p>Cannot parse group from file</p> <p>Cannot parse port from file</p> <p>Cannot parse DocumentRoot from file</p> </dd> 
<dt>unknown</dt> 
<dd>Location of httpd.conf file? <p>Enter Apache user name</p> </dd>
</dl>
<p><i>group</i></p>
<p>Returns the name of the Apache user group. This value is collected from the Apache configuration file as returned by &quot;conf_file()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for Apache configuration file <p>Executing `httpd -V`</p> <p>Parsing Apache configuration file</p> </dd> 
<dt>error</dt> 
<dd>No Apache config file found <p>Cannot parse user from file</p> <p>Cannot parse group from file</p> <p>Cannot parse port from file</p> <p>Cannot parse DocumentRoot from file</p> </dd> 
<dt>unknown</dt> 
<dd>Location of httpd.conf file? <p>Enter Apache user group name</p> </dd>
</dl>
<p><i>port</i></p>
<p>Returns the port number on which Apache listens. This value is collected from Apache configuration file as returned by &quot;conf_file()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for Apache configuration file <p>Executing `httpd -V`</p> <p>Parsing Apache configuration file</p> </dd> 
<dt>error</dt> 
<dd>No Apache config file found <p>Cannot parse user from file</p> <p>Cannot parse group from file</p> <p>Cannot parse port from file</p> <p>Cannot parse DocumentRoot from file</p> </dd> 
<dt>unknown</dt> 
<dd>Location of httpd.conf file? <p>Enter Apache TCP/IP port number</p> </dd>
</dl>
<p><i>doc_root</i></p>
<p>Returns the local physical path where web pages are stored. This value is collected from Apache configuration file as returned by &quot;conf_file()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for Apache configuration file <p>Executing `httpd -V`</p> <p>Parsing Apache configuration file</p> </dd> 
<dt>error</dt> 
<dd>No Apache config file found <p>Cannot parse user from file</p> <p>Cannot parse group from file</p> <p>Cannot parse port from file</p> <p>Cannot parse DocumentRoot from file</p> </dd> 
<dt>unknown</dt> 
<dd>Location of httpd.conf file? <p>Enter DocumentRoot actual directory</p> </dd>
</dl>
<p><i>cgibin_virtual</i></p>
<p>Returns the virtual path where cgi-bin programs are stored. This value is collected from Apache configuration file as returned by &quot;conf_file()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for Apache configuration file <p>Executing `httpd -V`</p> <p>Parsing Apache configuration file</p> </dd> 
<dt>error</dt> 
<dd>No Apache config file found <p>Cannot parse user from file</p> <p>Cannot parse group from file</p> <p>Cannot parse port from file</p> <p>Cannot parse ScriptAlias from file</p> </dd> 
<dt>unknown</dt> 
<dd>Location of httpd.conf file? <p>Enter ScriptAlias virtual directory</p> </dd>
</dl>
<p><i>cgibin_physical</i></p>
<p>Returns the physical path where cgi-bin programs are stored. This value is collected from Apache configuration file as returned by &quot;conf_file()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for Apache configuration file <p>Executing `httpd -V`</p> <p>Parsing Apache configuration file</p> </dd> 
<dt>error</dt> 
<dd>No Apache config file found <p>Cannot parse user from file</p> <p>Cannot parse group from file</p> <p>Cannot parse port from file</p> <p>Cannot parse ScriptAlias from file</p> </dd> 
<dt>unknown</dt> 
<dd>Location of httpd.conf file? <p>Enter ScriptAlias physical directory</p> </dd>
</dl>
<p><i>executable</i></p>

<pre>  my $executable = $apache-&gt;executable;
</pre>
<p>Returns the path to the Apache executable, which will be defined by one of the names returned by &quot;search_exe_names()&quot;. The executable is searched for in &quot;new()&quot;, so there are no events for this method.</p>
<p><i>httpd</i></p>

<pre>  my $httpd = $apache-&gt;httpd;
</pre>
<p>An alias for &quot;executable()&quot;.</p>
<p><i>bin_dir</i></p>

<pre>  my $bin_dir = $apache-&gt;bin_dir;
</pre>
<p>Returns the SQLite binary directory path. App::Info::HTTPD::Apache simply retrieves it as the directory part of the path to the HTTPD executable.</p>
<p><i>inc_dir</i></p>

<pre>  my $inc_dir = $apache-&gt;inc_dir;
</pre>
<p>Returns the Apache include directory path. App::Info::HTTPD::Apache simply looks for the <i>include</i> or <i>inc</i> directory under the <i>httpd_root</i> directory, as returned by &quot;httpd_root()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -V` <p>Searching for include directory</p> </dd> 
<dt>error</dt> 
<dd>Unable to extract compile settings from `httpd -V` <p>Cannot parse HTTPD root from `httpd -V`</p> <p>Cannot find include directory</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid HTTPD root <p>Enter a valid Apache include directory</p> </dd>
</dl>
<p><i>lib_dir</i></p>

<pre>  my $lib_dir = $apache-&gt;lib_dir;
</pre>
<p>Returns the Apache library directory path. App::Info::HTTPD::Apache simply looks for the <i>lib</i>, <i>modules</i>, or <i>libexec</i> directory under the HTTPD root&gt; directory, as returned by &quot;httpd_root()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -V` <p>Searching for library directory</p> </dd> 
<dt>error</dt> 
<dd>Unable to extract compile settings from `httpd -V` <p>Cannot parse HTTPD root from `httpd -V`</p> <p>Cannot find library directory</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid HTTPD root <p>Enter a valid Apache library directory</p> </dd>
</dl>
<p><i>so_lib_dir</i></p>

<pre>  my $so_lib_dir = $apache-&gt;so_lib_dir;
</pre>
<p>Returns the Apache shared object library directory path. Currently, this directory is assumed to be the same as the lib directory, so this method is simply an alias for &quot;lib_dir&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -V` <p>Searching for library directory</p> </dd> 
<dt>error</dt> 
<dd>Unable to extract compile settings from `httpd -V` <p>Cannot parse HTTPD root from `httpd -V`</p> <p>Cannot find library directory</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid HTTPD root <p>Enter a valid Apache library directory</p> </dd>
</dl>
<p><i>static_mods</i></p>
<p>Returns a list (in an array context) or an anonymous array (in a scalar context) of all of the modules statically compiled into Apache. These are collected from the system call &quot;`httpd -l`&quot;. If Apache is not installed, &quot;static_mods()&quot; returns an empty list in an array context or an empty anonymous array in a scalar context.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -l`</dd> 
<dt>error</dt> 
<dd>Unable to extract needed data from `httpd -l`</dd>
</dl>
<p><i>shared_mods</i></p>
<p>Returns a list (in an array context) or an anonymous array (in a scalar context) of all of the shared modules compiled for Apache. These are collected by searching for all files ending in <i>.so</i> in the directory returned from the system call &quot;`apxs -q LIBEXECDIR`&quot;. If Apache is not installed, &quot;shared_mods()&quot; returns an empty list in an array context or an empty anonymous array in a scalar context.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for apxs <p>Executing `apxs -q LIBEXECDIR`</p> </dd> 
<dt>error</dt> 
<dd>Unable to extract module directory name from `apxs -q LIBEXECDIR`</dd>
</dl>
<p><i>mod_so</i></p>
<p>Boolean method that returns true when mod_so has been compiled into Apache, and false if it has not. The presence or absence of mod_so is determined by the system call &quot;`httpd -l`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -l`</dd> 
<dt>error</dt> 
<dd>Unable to extract needed data from `httpd -l`</dd>
</dl>
<p><i>mod_perl</i></p>
<p>Boolean method that returns true when mod_perl has been statically compiled into Apache, and false if it has not. The presence or absence of mod_perl is determined by the system call &quot;`httpd -l`&quot; or, for a dynamic mod_perl, by the contents of the directory returned by the system call &quot;`apxs -q LIBEXECDIR`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `httpd -l` <p>Looking for apxs</p> <p>Executing `apxs -q LIBEXECDIR`</p> </dd> 
<dt>error</dt> 
<dd>Unable to extract needed data from `httpd -l`</dd>
</dl>
<p><i>home_url</i></p>

<pre>  my $home_url = $apache-&gt;home_url;
</pre>
<p>Returns the Apache home page URL.</p>
<p><i>download_url</i></p>

<pre>  my $download_url = $apache-&gt;download_url;
</pre>
<p>Returns the Apache download URL.</p>
<p><i>search_exe_names</i></p>

<pre>  my @search_exe_names = $apache-&gt;search_exe_names;
</pre>
<p>Returns a list of possible names for the Apache executable; <i>.exe</i> is appended to each on Win32. By default, the names are:</p>
<dl> 
<dt>httpd</dt> 
 
<dt>httpd2</dt> 
 
<dt>apache-perl</dt> 
 
<dt>apache</dt> 
 
<dt>apache2</dt> 

</dl>
<p><i>search_bin_dirs</i></p>

<pre>  my @search_bin_dirs = $apache-&gt;search_bin_dirs;
</pre>
<p>Returns a list of possible directories in which to search an executable. Used by the &quot;new()&quot; constructor to find an executable to execute and collect application info. The found directory will also be returned by the &quot;bin_dir&quot; method.</p>
<p>The list of directories by default consists of the path as defined by &quot;File::Spec-&gt;path&quot; and the value returned by &quot;Apache2::BuildConfig-&gt;new-&gt;{APXS_BINDIR}&quot; (if Apache2::BuildConfig is installed), as well as the following directories:</p>
<dl> 
<dt>/usr/local/apache/bin</dt> 
 
<dt>/usr/local/apache2/bin</dt> 
 
<dt>/opt/apache/bin</dt> 
 
<dt>/opt/apache2/bin</dt> 
 
<dt>/usr/local/bin</dt> 
 
<dt>/usr/local/sbin</dt> 
 
<dt>/usr/bin</dt> 
 
<dt>/usr/sbin</dt> 
 
<dt>/bin</dt> 
 
<dt>/etc/httpd/bin</dt> 
 
<dt>/etc/apache/bin</dt> 
 
<dt>/etc/apache2/bin</dt> 
 
<dt>/home/httpd/bin</dt> 
 
<dt>/home/apache/bin</dt> 
 
<dt>/home/apache2/bin</dt> 
 
<dt>/sw/bin</dt> 
 
<dt>/sw/sbin</dt> 
 
<dt>/web/httpd</dt> 

</dl>
<p><i>search_lib_dirs</i></p>

<pre>  my @search_lib_dirs = $apache-&gt;search_lib_dirs;
</pre>
<p>Returns a list of possible directories in which to search for Apache libraries. By default, it returns this list of directories, each appended to the name of the directory returned by &quot;httpd_root()&quot;:</p>
<dl> 
<dt>lib</dt> 
 
<dt>modules</dt> 
 
<dt>libexec</dt> 

</dl>
<p><i>search_inc_dirs</i></p>

<pre>  my @search_inc_dirs = $apache-&gt;search_inc_dirs;
</pre>
<p>Returns a list of possible directories in which to search for Apache include files. By default, it returns this list of directories, each appended to the name of the directory returned by &quot;httpd_root()&quot;:</p>
<dl> 
<dt>include</dt> 
 
<dt>inc</dt> 

</dl>
<p><i>search_conf_names</i></p>

<pre>  my @search_conf_dirs = $apache-&gt;search_conf_dirs;
</pre>
<p>Returns a list of possible names for Apache configuration files. These will be used bye the &quot;conf_file()&quot; method to search for Apache configuration files. By Default, the possible configuration file names are:</p>
<dl> 
<dt><i>httpd.conf</i></dt> 
 
<dt><i>httpd.conf.default</i></dt> 

</dl>
<p><i>search_conf_dirs</i></p>

<pre>  my @search_conf_dirs = $apache-&gt;search_conf_dirs;
</pre>
<p>Returns a list of directories in which the &quot;conf_file()&quot; method will search for Apache configuration files.</p>
<dl> 
<dt>/usr/share/doc/apache-perl</dt> 
 
<dt>/etc/httpd</dt> 

</dl> <h3>Other Executable Methods</h3>
<p>These methods return the complete paths to their like-named executables. Apache comes with a fair number of them; we provide these methods to provide a path to a subset of them. Each method, when called, checks for an executable in the directory returned by &quot;bin_dir()&quot;. The name of the executable must be one of the names returned by the corresponding &quot;search_*_names&quot; method.</p>
<p>The available executable methods are:</p>
<dl> 
<dt>ab</dt> 
 
<dt>apachectl</dt> 
 
<dt>apxs</dt> 
 
<dt>htdigest</dt> 
 
<dt>htpasswd</dt> 
 
<dt>logresolve</dt> 
 
<dt>rotatelogs</dt> 

</dl>
<p>And the corresponding search names methods are:</p>
<dl> 
<dt>search_ab_names</dt> 
 
<dt>search_apachectl_names</dt> 
 
<dt>search_apxs_names</dt> 
 
<dt>search_htdigest_names</dt> 
 
<dt>search_htpasswd_names</dt> 
 
<dt>search_logresolve_names</dt> 
 
<dt>search_rotatelogs_names</dt> 

</dl>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for executable</dd> 
<dt>confirm</dt> 
<dd>Path to executable?</dd> 
<dt>unknown</dt> 
<dd>Path to executable?</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p>It's likely that a lot more can be done to collect data about Apache. The methodology for determining the lib, inc, bin, and so_lib directories in particular may be considered rather weak. And the Port number can be specified multiple ways (and times!) in an Apache configuration file. Patches from those who know a great deal more about interrogating Apache will be most welcome.</p> <h2>TO DO</h2>
<p>Add method to return the names of available DSOs. These should either be parsed from the <i>httpd.conf</i> file or &quot;glob&quot;bed from the file system.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt; based on code by Sam Tregar &lt;sam@tregar.com&gt;.</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event handling interface.</p>
<p>App::Info::HTTPD is the App::Info::HTTP::Apache parent class.</p>
<p>Apache and mod_perl_mod_perl document mod_perl.</p>
<p>&lt;http://httpd.apache.org/&gt; is the Apache web server home page.</p>
<p>&lt;http://perl.apache.org/&gt; is the mod_perl home page.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
