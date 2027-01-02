---
title: "snow-chibi.scm(1)"
name: "snow-chibi-scm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snow-chibi-scm/"
description: "snow-chibi – Snow package manager"
---

<p>snow-chibi – Snow package manager</p>
 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>snow-chibi</code></td> <td>[<i>options</i>] <i>command</i> [<i>arguments</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Chibi Scheme comes with a package manager based on <a href="https://small.r7rs.org/wiki/Snow/">Snow2</a> which can be used to share R7RS libraries. Packages are distributed as tar gzipped files called &quot;snowballs&quot; and may contain multiple libraries.</p>

 <h2>COMMANDS</h2> <h3>Querying packages and status</h3>
<p>By default snow-chibi looks for packages in <a href="http://snow-fort.org/">the public repository</a>, though you can customize this with the <b>--repo</b> option. Packages can be browsed on the site, but you can also search and query from the command-line tool.</p>

<dl> 
<dt><b>search <i>terms </i>...</b></dt> 
<dd>Print a list of available packages matching the given keywords.  </dd> 
<dt><b>show <i>names </i>...</b></dt> 
<dd>Show detailed information for the listed packages, which can be sexp library names or the dotted shorthand used by Chibi Scheme. For example, <pre>snow-chibi show &quot;(chibi match)&quot;
    </pre> can be shortened as <pre>snow-chibi show chibi.match
    </pre> .  </dd> 
<dt><b>status <i>names </i>...</b></dt> 
<dd>Print the installed version of the given packages. Uninstalled packages will not be shown. If no names are given, prints all currently installed packages.  </dd> 
<dt><b>implementations</b></dt> 
<dd>Print the currently installed Scheme implementations supported by <i>snow-chibi.</i> If an implementation is found but has an older version, a warning is printed.  </dd>
</dl> <h3>Managing packages</h3>
<p>The basic package management functionality, installing upgrading and removing packages.</p>

<dl> 
<dt><b>install <i>names </i>...</b></dt> 
<dd>Install the given packages. Package names can be sexp lists or use the dotted shorthand. Explicit names for packages are optional, as a package can always be referred to by the name of any library it contains. If multiple packages provide libraries with the same name, you will be asked to confirm which implementation to install.  </dd>
<dd>You can also bypass the repository and install a manually downloaded snowball by giving a path to that file instead of a name.  </dd></dl>
<dl> 
<dt><b>upgrade <i>names </i>...</b></dt> 
<dd>Upgrade the packages if new versions are available. If no names are given, upgrades all eligible packages.  </dd> 
<dt><b>remove <i>names </i>...</b></dt> 
<dd>Uninstalls the given packages. If the packages were not installed with <i>snow-chibi</i> they cannot be removed.  </dd> 
<dt><b>update</b></dt> 
<dd><i>snow-chibi</i> keeps a local cache of the remote repository and updates only periodically for performance, but you can force an update with this command.  </dd> 
<dt><b>index <i>files </i>...</b></dt> 
<dd>If you have installed a package manually you can use this command to move the package under <i>snow-chibi</i> supervision. Just pass the path to the package files containing the installed R7RS library.  </dd>
</dl> <h3>Authoring packages</h3>
<p>Creating packages can be done with the <b>package</b> command, though other commands allow for uploading to public repositories.</p>

<dl> 
<dt><b>package <i>files </i>...</b></dt> 
<dd>Create a package snowball from the given files, which should be R7RS library files containing define-library forms. Include files are inferred and packaged automatically. You can share packages directly, or upload them to a snow repository for easy automated install.  </dd> 
<dt><b>upload <i>files </i>...</b></dt> 
<dd>Sign and upload to the default snow host. The files may either be .tgz package files, or files containing define-library forms as in the <b>package</b> command, from which packages are generated automatically. Before you can upload to the default host a key must be generated and registered first with the <b>gen-key</b> and <b>reg-key</b> commands.  </dd> 
<dt><b>gen-key</b></dt> 
<dd>Create a new key, with your name, email address, and optionally an RSA public key pair (disabled by default in the current implementation). The key is saved locally to ~/.snow/priv-key.scm. You need to register it with <b>reg-key</b> before it can be used for uploads.  </dd> 
<dt><b>reg-key</b></dt> 
<dd>Register your key on the default Snow host.  </dd> 
<dt><b>sign <i>file</i></b></dt> 
<dd>Sign a file with your key and write it to the .sig file. This can be used with the verify command for testing, but otherwise is not needed as the upload command generates the signature automatically.  </dd> 
<dt><b>verify <i>sig-file</i></b></dt> 
<dd>Print a message verifying if a signature is valid.  </dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>help</b></dt> 
<dd>Prints command-line reference.  </dd>
</dl> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print additional informative messages.  </dd> 
<dt><b>-y</b>, <b>--always-yes</b></dt> 
<dd>Answer all questions with yes.  </dd> 
<dt><b>-n</b>, <b>--always-no</b></dt> 
<dd>Answer all questions with no.  </dd>
</dl> <h3>Implementation selection</h3>
<p>The following options are used to select implementations for which the packages are installed. By default the packages are installed only for Chibi Scheme. You can use the <b>implementations</b> command to list available implementations.</p>

<dl> 
<dt><b>--impls=<i>impl1</i>,<i>impl2</i>...</b></dt> 
<dd>Comma-separated list of implementations for which libraries are to be installed. <p>Use <b>all</b> to install for all available implementations.</p>  </dd> 
<dt><b>--program-implementation=<i>impl</i></b></dt> 
<dd>Implementation for which to install executable programs.  </dd>
</dl> <h3>Package verification</h3>
<p>The following options can be used to manually override or enforce consistency and authenticity checks for installed or uploaded packages.</p>

<dl> 
<dt><b>--require-sig</b></dt> 
<dd>Verify signatures on packages before installing them.  </dd> 
<dt><b>--ignore-sig</b></dt> 
<dd>Do not verify package signatures when installing.  </dd> 
<dt><b>--ignore-digest</b></dt> 
<dd>Do not verify package checksums when installing.  </dd> 
<dt><b>--skip-digest</b></dt> 
<dd>Do not compute checksums when making packages if there is no signing key configured.  </dd> 
<dt><b>--skip-version-checks</b></dt> 
<dd>Do not verify implementation versions for compatibility.  </dd> 
<dt><b>--sign-uploads</b></dt> 
<dd>Sign uploaded packages with the signing key if it is configured.  </dd>
</dl> <h3>Package installation</h3>
<p>The following options modify the default behavior of the <b>install</b> and <b>upgrade</b> commands when installing packages.</p>

<dl> 
<dt><b>--skip-tests</b></dt> 
<dd>Do not run tests even if they are present.  </dd> 
<dt><b>--show-tests</b></dt> 
<dd>Show test output even if they are successful.  </dd> 
<dt><b>--install-tests</b></dt> 
<dd>Install test-only libraries. Normally these are skipped.  </dd> 
<dt><b>--auto-upgrade-dependencies</b></dt> 
<dd>Upgrade installed dependencies when newer versions are available.  </dd> 
<dt><b>--use-sudo</b>=<b></b>{<b>always</b>|<b>never</b>|<b>as-needed</b>}</dt> 
<dd>Normally <b>sudo</b> is used only when necessary to install system files. Use this option to override the default.  </dd>
</dl> <h3>Repository configuration</h3>
<p>The following options are used to override the defaults for custom repository configuration.</p>

<dl> 
<dt><b>--host=<i>URI</i></b></dt> 
<dd>Base URI of Snow repository. <p>http://snow-fort.org is used by default.</p>  </dd> 
<dt><b>--repo=<i>URI</i>,<i>path</i>...</b></dt> 
<dd>Comma-separated list of URIs or paths of Snow repositories.  </dd> 
<dt><b>--update-strategy</b>=<b></b>{<b>always</b>|<b>never</b>|<b>cache</b>|<b>confirm</b>}</dt> 
<dd>Specify when to refresh repository cache. By default the cache is refreshed automatically every 3 hours. You can also force an update, prohibit any updates, or ask for an interactive prompt.  </dd>
</dl> <h3>Key generation and registration</h3>
<p>The following options control the <b>gen-key</b> and <b>reg-key</b> commands used for generating new signature keys.</p>

<dl> 
<dt><b>--name=<i>string</i></b></dt> 
<dd>Name to be associated with the key. If not specified, the name will be prompted interactively.  </dd> 
<dt><b>--email=<i>string</i></b></dt> 
<dd>Email to be associated with the key. If not specified, the address will be prompted interactively.  </dd> 
<dt><b>--uri=<i>URI</i></b></dt> 
<dd>URI of the repository where <b>reg-key</b> should upload the key, if not the default host.  </dd> 
<dt><b>--gen-rsa-key</b></dt> 
<dd>Enable RSA key generation.  </dd> 
<dt><b>--bits=<i>number</i></b></dt> 
<dd>Length of RSA key to use, between 256 and 2048 bits.  </dd> 
<dt><b>--gen-key-in-process</b></dt> 
<dd>Generate RSA key without spawning a child interpreter.  </dd>
</dl> <h3>Signature options</h3>
<p>The following options are used by the <b>sign</b> command.</p>

<dl> 
<dt><b>--output=<i>filename</i></b></dt> 
<dd>Store signature in the specified file rather than using the *.sig extension with the input.  </dd> 
<dt><b>--digest</b>=<b></b>{<b>md5</b>|<b>sha-224</b>|<b>sha-256</b>}</dt> 
<dd>Message digest function to use. SHA-256 is the default.  </dd> 
<dt><b>--email=<i>string</i></b></dt> 
<dd>Email address to associate with the signature.  </dd>
</dl> <h3>Package metadata</h3>
<p>The following options specify the information that <b>package</b> and <b>upload</b> commands record in the created packages. Most of these data fields can be reused and specified in the configuration file, see the <b>EASY PACKAGING</b> section for details.</p>

<dl> 
<dt><b>--name=<i>sexp</i></b></dt> 
<dd>Name of the package. Either an sexp library name or the dotted shorthand.  </dd> 
<dt><b>--description=<i>string</i></b></dt> 
<dd>Short textual description of the package.  </dd> 
<dt><b>--version=<i>major.minor.patch</i></b></dt> 
<dd>Version of the package.  </dd> 
<dt><b>--version-file=<i>path</i></b></dt> 
<dd>Specify a text file with the version string. <p>If both <b>--version</b> and <b>--version-file</b> are present then <b>--version</b> takes priority.</p>  </dd> 
<dt><b>--programs=<i>prog1</i>,<i>prog2</i>...</b></dt> 
<dd>Comma-separated list of executable programs installed by this package.  </dd> 
<dt><b>--data-files=<i>file1</i>,<i>file2</i>...</b></dt> 
<dd>Comma-separated list of extra data files installed by this package.  </dd> 
<dt><b>--recursive</b></dt> 
<dd>Recursively visit and package subdependencies as well.  </dd> 
<dt><b>--authors=<i>author1</i>,<i>author2</i>...</b></dt> 
<dd>Comma-separated list of the package authors. Names may be followed by email addresses:  <pre>snow-chibi --authors=&quot;A. U. Thor &lt;thor@example.com&gt;&quot; ...
    </pre>  </dd> 
<dt><b>--maintainers=<i>maintainter1</i>,<i>maintainter2</i>...</b></dt> 
<dd>Comma-separated list of the package maintainers. Format is the same as for the <b>--authors</b> list.  </dd> 
<dt><b>--license=<i>name</i></b></dt> 
<dd>Package license, such as &quot;gpl&quot;. Please consult the <a href="https://small.r7rs.org/wiki/Snow/">Snow specification</a> for the full list of supported license codes.  </dd> 
<dt><b>--doc-from-scribble</b></dt> 
<dd>Automatically generate package documentation from Scribble literate comments. See <b>chibi-doc</b>(1) for details.  </dd> 
<dt><b>--doc=<i>path</i></b></dt> 
<dd>Explicit documentation file to include with the package.  </dd> 
<dt><b>--test=<i>path</i></b></dt> 
<dd>Name of the test program containing test suite to run when installing the package.  </dd> 
<dt><b>--test-library=<i>sexp</i></b></dt> 
<dd>Name of the library in the package exporting a (run-tests) function that runs the test suite.  </dd> 
<dt><b>--output-dir=<i>path</i></b></dt> 
<dd>Directory where to put the resulting package. By default, the packages are created in the current directory.  </dd> 
<dt><b>--output=<i>path</i></b></dt> 
<dd>Save the resulting package under the specified name. <p>Normally, the package file name is derived from the name and version of the package. Use this option to set the file name explicitly, it can be either a relative or an absolute path.</p>  </dd> 
<dt><b>--sig-file=<i>path</i></b></dt> 
<dd>Existing signature file to use when uploading a package.  </dd> 
<dt><b>--uri=<i>URI</i></b></dt> 
<dd>Repository where the package should be uploaded, if not the default host.  </dd>
</dl> <h3>Path configuration</h3>
<p>The following options are used to override defaults for local paths used for installing packages. Normally these are selected automatically based on the environment and the implementation for which the package is installed.</p>

<dl> 
<dt><b>--local-root-repository=<i>path</i></b></dt> 
<dd>Repository cache directory for root.   </dd> 
<dt><b>--local-user-repository=<i>path</i></b></dt> 
<dd>Repository cache directory for non-root users.   </dd> 
<dt><b>--install-prefix=<i>path</i></b></dt> 
<dd>Prefix directory for installation.   </dd> 
<dt><b>--install-source-dir=<i>path</i></b></dt> 
<dd>Where to install library source code.   </dd> 
<dt><b>--install-library-dir=<i>path</i></b></dt> 
<dd>Where to install compiled shared libraries.   </dd> 
<dt><b>--install-binary-dir=<i>path</i></b></dt> 
<dd>Where to install executable programs.   </dd> 
<dt><b>--install-data-dir=<i>path</i></b></dt> 
<dd>Where to install data files.   </dd> 
<dt><b>--library-extension=<i>string</i></b></dt> 
<dd>Filename extension for libraries (*.sld is the default for Chibi Scheme).  </dd> 
<dt><b>--library-separator=<i>string</i></b></dt> 
<dd>Path separator to use for library components (&quot;/&quot; is the default).  </dd> 
<dt><b>--library-path=<i>path1</i>,<i>path2</i>...</b></dt> 
<dd>Comma-separated list of additional paths to search for local libraries.  </dd>
</dl> <h3>Installation tools</h3>
<p>The following options are used to override defaults for tools used for installing packages. Normally they are selected automatically based on the environment and the implementation for which the package is installed.</p>

<dl> 
<dt><b>--builder</b>=<b></b>{<b>chibi</b>|<b>chicken</b>|<b>cyclone</b>}</dt> 
<dd>Name of the builder to use for compiling libraries.  </dd> 
<dt><b>--installer</b>=<b></b>{<b>chicken</b>|<b>cyclone</b>}</dt> 
<dd>Name of the installer to use for library files.  </dd> 
<dt><b>--program-builder</b>=<b></b>{<b>chicken</b>|<b>cyclone</b>}</dt> 
<dd>Name of the program builder to use for executables.  </dd> 
<dt><b>--scheme-script=<i>command</i></b></dt> 
<dd>Shell command to use for running Scheme scripts. You can pass additional arguments by separating them with spaces, for example:  <pre>snow-chibi --scheme-script=&quot;chibi-scheme -s&quot; install ...
    </pre>  </dd> 
<dt><b>--scheme-program-command=<i>command</i></b></dt> 
<dd>Shell command to use for running Scheme programs. You can pass additional arguments by separating them with spaces, like in <b>--scheme-script.</b>  </dd> 
<dt><b>--chibi-path=<i>path</i></b></dt> 
<dd>Path to Chibi Scheme executable. <p>By default <b>chibi-scheme</b> is expected to be available.</p>  </dd> 
<dt><b>--cc=<i>path</i></b></dt> 
<dd>Path to C compiler. <p>This overrides the <b>CC</b> environment variable.</p>  </dd> 
<dt><b>--cflags=<i>flags</i></b></dt> 
<dd>Additional flags for the C compiler. <p>This overrides the <b>CFLAGS</b> environment variable.</p>  </dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>--use-curl</b></dt> 
<dd>Use cURL for file uploads. Make sure that it is installed and available as <b>curl</b> in the search path.  </dd> 
<dt><b>--sexp</b></dt> 
<dd>Output information in machine-readable sexp format instead of the default human-readable output.  </dd>
</dl> <h2>EASY PACKAGING</h2>
<p>To encourage sharing code it's important to make it as easy as possible to create packages, while encouraging documentation and tests. In particular, you should never need to duplicate information anywhere. Thus the <b>package</b> command automatically locates and packages include files (and data, and FFI files) and determines dependencies for you. In addition, it can automatically handle versions, docs and tests:</p>
 <dl> 
<dt>•</dt> 
<dd>version can come explicitly from the <b>--version</b> option, or the <b>--version-file=<i>file</i></b> <i>option</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>docs can come explicitly from the <b>--doc=<i>file</i></b> <i>option, or be extracted automatically from literate documentation with</i> <b>--doc-for-scribble</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>tests can come either explicitly from the <b>--test=<i>program</i></b> <i>option, or the</i> <b>--test-library=<i>lib-name</i></b> <i>which will generate a program to run just the run-tests thunk in that library</i></dd>
</dl> <p>Other useful meta-info options include:</p>

<dl> 
<dt><b>--authors</b></dt> 
<dd>comma-delimited list of the package authors  </dd> 
<dt><b>--maintainers</b></dt> 
<dd>comma-delimited list of the package maintainers  </dd> 
<dt><b>--license</b></dt> 
<dd>the package license  </dd>
</dl>
<p>These three are typically always the same, so it's useful to save them in your ~/.snow/config.scm file. This file contains a single sexp and can specify any option, for example:</p>

<pre>((repository-uri &quot;http://alopeke.gr/repo.scm&quot;)
 (command
  (package
   (authors &quot;Socrates &lt;hemlock@aol.com&gt;&quot;)
   (doc-from-scribble #t)
   (version-file &quot;VERSION&quot;)
   (test-library (append-to-last -test))
   (license gpl))))
</pre>
<p>Top-level snow options are represented as a flat alist. Options specific to a command are nested under (command (<i>name</i> ...)), with most options here being for package. Here unless overridden on the command-line, all packages will use the given author and license, try to extract literate docs from the code, look for a version in the file named &quot;VERSION&quot;, and try to find a test suite with the same library name appended with -test; e.g. for the library (socratic method), the test library would be (socratic method-test). This form is an alternate to using an explicit test-library name, and encourages you to keep your tests close to the code they test. In the typical case, if using these conventions, you can thus simply run <b>snow-chibi package <i>lib-file</i></b> <i>without any other options.</i></p>
<p>Use can use the <b>SNOW_CHIBI_CONFIG</b> environment variable to specify the path to the configuration file explicitly, rather than using the default ~/.snow/config.scm</p>
 <h2>AUTHORS</h2>
<p>Alex Shinn</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs <a href="https://github.com/ashinn/chibi-scheme">on Github</a>.</p>
 <h2>SEE ALSO</h2>
<p><b>chibi-scheme</b>(1)</p>
