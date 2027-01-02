---
title: "File::Util::Manual(3)"
name: "file-util-manual"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-util-manual/"
description: "File::Util::Manual – File::Util Reference"
---

<p>File::Util::Manual – File::Util Reference</p> <h2>VERSION</h2>
<p>version 4.201720</p> <h2>INTRODUCTION</h2>
<p>This manual is is the complete reference to all available public methods for use in File::Util. It also touches on a few other topics as set forth below.</p>
<p>For a &quot;nutshell&quot;-type reference full of actual small example code snippets, take a look at the File::Util::Manual::Examples</p>
<p>For examples of full Programs using File::Util, take a look at the File::Util::Cookbook.</p> <h3>The layout of the Manual</h3>
<p>Now we'll start out with some brief notes about what File::Util is (and isn't), then we'll talk about the syntax used in File::Util. After that we discuss custom error handling and diagnostics in File::Util. Finally, the rest of this document will cover File::Util's object methods, one by one, with brief usage examples.</p> <h3>What File::Util Is</h3>
<p>File::Util is a &quot;Pure Perl&quot; library that provides you with several easy-to-use tools to wrangle files and directories. It has higher order methods (that's fancy talk for saying that you can feed subroutine references to some of File::Util's object methods and they will be treated like &quot;callbacks&quot;).</p>
<p>File::Util is mainly Object-Oriented Perl, but strives to be gentle and accommodating to those who do not know about or who do not like &quot;OO&quot; interfaces. As such, many of the object methods available in File::Util can also be imported into your namespace and <i>used like regular subroutines</i> to make short work of simple tasks.</p>
<p>For more advanced tasks and features, you will need to use File::Util's object-oriented interface. Don't worry, it's easy, and there are plenty of examples here in the documentation to get you off to a great and productive start. If you run into trouble, help is available.</p>
<p>File::Util tries its best to adhere to these guiding principles:</p>
<dl> 
<dt><b>Be easy</b></dt> 
<dd>Make hard things easier and safer to do while avoiding common mistakes associated with file handling in Perl. Code using File::Util will automatically be abiding by best practices with regard to Perl IO. <p>File::Util makes the right decisions for you with regard to all the little details involved in the vast majority of file-related tasks. File locking is automatically performed for you! File handles are always lexically scoped. Safe reads and writes are performed with hard limits on the amount of RAM you are allowed to consume in your process per file read. (You can adjust the limits.)</p> </dd> 
<dt><b>Be portable</b></dt> 
<dd>We make sure that File::Util is going to work on your computer or virtual machine. If you run Windows, Mac, Linux, BSD, some flavor of Unix, etc... File::Util should work right out of the box. There are currently no platforms where Perl runs that we do not support. If Perl can run on it, File::Util can run on it. If you want unicode support, however, you need to at least be running Perl 5.8 or better.</dd> 
<dt><b>Be compatible</b></dt> 
<dd>File::Util has been around for a long time, and so has Perl. We'd like to think that this is because they are good things! This means there is a lot of backward-compatibility to account for, even within File::Util itself. <p>In the last several years, there has never been a release of File::Util that intentionally broke code running a previous version. We are unaware of that even happening. File::Util is written to support both old and new features, syntaxes, and interfaces with full backward-compatibility.</p> </dd> 
<dt><b>Be helpful</b></dt> 
<dd>If requested, File::Util outputs extremely detailed error messages when something goes wrong in a File::Util operation. The diagnostic error messages not only provide information about what went wrong, but also hints on how to fix the problem. <p>These error messages can easily be turned on and off. See DIAGNOSTICS for the details.</p> </dd> 
<dt><b>Be Pure</b></dt> 
<dd>File::Util uses no XS or C underpinnings that require you to have a compiler or make utility on your system in order to use it. Simply follow standard installation procedures (INSTALLATION) and you're done. No compiling required.</dd>
</dl> <h3>What File::Util Is NOT</h3>
<p>File::Util offers significant performance increases over other modules for most directory-walking and searching, whether doing so in a single directory or in many directories recursively. <i>(See also the benchmarking</i> <i>and profiling scripts included in the performance subdirectory as part of</i> <i>this distribution)*</i></p>
<p>However File::Util is <b>NOT</b> a single-purpose file-finding/searching utility like File::Find::Rule which offers a handful of extra built-in search features that File::Util does not give you out of the box, such as searching for files by owner/group or size. It is possible to accomplish the same things by taking advantage of File::Util's callbacks if you want to, but this isn't the &quot;one thing&quot; File::Util was built to do.</p>
<p><i>*Sometimes it doesn't matter how fast you can search through a directory 1000</i> <i>times. Performance alone isn't the best criteria for choosing a module.</i></p> <h2>SYNTAX</h2>
<p>In the past, File::Util relied on an older method invocation syntax that was not robust enough to support the newer features that have been added since version 4.0. In addition to making new features possible, the new syntax is more in keeping with what the Perl community has come to expect from its favorite modules, like Moose and DBIx::Class.</p> <h3>OLD Syntax Example</h3>
<pre>   # this legacy syntax looks clunky and kind of smells like shell script
   $f-&gt;list_dir( '/some/dir', '--recurse', '--as-ref', '--pattern=[^\d]' );
</pre> <h3>NEW Syntax Example (Does Much More)</h3>
<pre>   # This syntax is much more robust, and supports new features
   $f-&gt;list_dir(
      '/some/dir' =&gt; {
         files_match    =&gt; { or  =&gt; [ qr/bender$/, qr/^flexo/   ] },
         parent_matches =&gt; { and =&gt; [ qr/^Planet/, qr/Express$/ ] },
         callback       =&gt; \&amp;deliver_interstellar_shipment,
         files_only     =&gt; 1,
         recurse        =&gt; 1,
         as_ref         =&gt; 1,
      }
   )
</pre>
<p>If you already have code that uses the old syntax, DON'T WORRY -- it's still fully supported behind the scenes. However, for new code that takes advantage of new features like higher order functions (callbacks), or advanced matching for directory listings, you'll need to use the syntax as set forth in this document. The old syntax isn't covered here, because you shouldn't use it anymore.</p>
<p><i></i><i>An Explanation Of The &quot;Options Hashref&quot;</i><i></i></p>
<p>As shown in the code example above, the new syntax uses hash references to specify options for calls to File::Util methods. This documentation refers to these as the &quot;options hashref&quot;. The code examples below illustrates what they are and how they are used. Advanced Perl programmers will recognize these right away.</p>
<p>NOTE: <i>&quot;hashref&quot; is short for &quot;hash reference&quot;.</i> Hash references use curly brackets and look like this:</p>

<pre>   my $hashref = { name =&gt; 'Larry', language =&gt; 'Perl', pet =&gt; 'Velociraptor' };
</pre>
<p>File::Util uses these hash references as argument modifiers that allow you to enable or disable certain features or behaviors, so you get the output you want, like this:</p>

<pre>   my $result = $ftl-&gt;some_method_call( arg1, arg2, { options hashref } );
                                                    # ^^^^^^^^^^^^^^^ #
</pre>
<p>A couple of real examples would look like this:</p>

<pre>   $ftl-&gt;write_file( '/some/file.txt', 'Hello World!', { mode =&gt; 'append' } );
                                                       # ^^^^^^^^^^^^^^^^ #
   $ftl-&gt;list_dir( '/home/dangerian' =&gt; { recurse =&gt; 1, files_only =&gt; 1 } );
                                        # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ #
</pre> <h2>ERROR HANDLING</h2> <h3>Feature Summary</h3>
<p>Managing potential errors is a big part of Perl IO. File::Util gives you several options. In fact, every single call to a File::Util method which accepts an &quot;options hashref&quot; can also include an error handling directive. File::Util has some pre-defined error handling behaviors that you can choose from, or you can supply your own error handler routine. This is accomplished via the <b></b><b>&quot;onfail&quot;</b><b></b> option.</p>
<p>As an added convenience, when you use this option with the File::Util constructor method, it sets the default error handling policy for all failures; in other words, you can set up one error handler for everything and never have to worry about it after that.</p>

<pre>   # Set every error to cause a warning instead of dying by default
   my $ftl = File::Util-&gt;new( { onfail =&gt; 'warn' } );
   $ftl-&gt;write_file( 'C:\\' =&gt; 'woof!' ); # now this call will warn and not die
</pre> <h3>Details</h3>
<p>The predefined <b></b><b>&quot;onfail&quot;</b><b></b> behaviors and their syntaxes are covered below.</p>
<dl> 
<dt>keyword: <b></b><b>&quot;die&quot;</b><b></b></dt> 
<dd>This is what File::Util already does: it calls &quot;CORE::die()&quot; with an error message when it encounters a fatal error, and your program terminates. <p>Example:</p>  <pre>   my $ftl = File::Util-&gt;new( ... { onfail =&gt; 'die' } );
    </pre> </dd> 
<dt>keyword: <b></b><b>&quot;zero&quot;</b><b></b></dt> 
<dd>When you use the predefined <b></b><b>&quot;zero&quot;</b><b></b> behavior as the &quot;onfail&quot; handler, File::Util will return a zero value (the integer 0) if it encounters a fatal error, instead of dying. File::Util won't warn about the error or abort execution. You will just get a zero back instead of what you would have gotten otherwise, and execution will continue as if no error happened. <p>Example:</p>  <pre>   my $content = File::Util-&gt;load_file( ... { onfail =&gt; 'zero' } );
    </pre> </dd> 
<dt>keyword: <b></b><b>&quot;undefined&quot;</b><b></b></dt> 
<dd>When you use the predefined <b></b><b>&quot;undefined&quot;</b><b></b> behavior as the &quot;onfail&quot; handler, if File::Util runs into a fatal error it will return &quot;undef&quot;. Execution will not be aborted, and no warnings will be issued. A value of undef will just get sent back to the caller instead of what you would have gotten otherwise. Execution will then continue on as if no error happened. <p>Note: This option usually makes more practical sense than &quot;onfail =&gt; 'zero'&quot;</p> <p>Example:</p>  <pre>   my $handle = File::Util-&gt;open_handle( ... { onfail =&gt; 'undefined' } );
    </pre> </dd> 
<dt>keyword: <b></b><b>&quot;warn&quot;</b><b></b></dt> 
<dd>When you use the predefined <b></b><b>&quot;warn&quot;</b><b></b> behavior as the &quot;onfail&quot; handler, File::Util will return &quot;undef&quot; if it encounters a fatal error, instead of dying. Then File::Util will emit a <b>warning</b> with details about the error, but will not abort execution. You will just get a warning message sent to STDERR and &quot;undef&quot; gets sent back to the caller instead of what you would have gotten otherwise. Other than the warning, execution will continue as if no error ever happened. <p>Example:</p>  <pre>   my $write_ok = File::Util-&gt;write_file( ... { onfail =&gt; 'warn' } );
    </pre> </dd> 
<dt>keyword: <b></b><b>&quot;message&quot;</b><b></b></dt> 
<dd>When you use the predefined <b></b><b>&quot;message&quot;</b><b></b> behavior as the &quot;onfail&quot; handler, if File::Util runs into a fatal error it will return an error message in the form of a string containing details about the problem. Execution will not be aborted, and no warnings will be issued. You will just get an error message sent back to the caller instead of what you would have gotten otherwise. Execution will then continue on as if no error happened. <p>Example:</p>  <pre>   my @files = File::Util-&gt;list_dir( ... { onfail =&gt; 'message' } );
    </pre> </dd> 
<dt><b></b><b>&quot;subroutine reference&quot;</b><b></b></dt> 
<dd>If you supply a code reference to the &quot;onfail&quot; option in a File::Util method call, it will execute that code if it encounters a fatal error. You must supply a true code reference, as shown in the examples below, either to a named or anonymous subroutine. <p>The subroutine you specify will receive two arguments as its input in &quot;@_&quot;. The first will be the text of the error message, and the second will be a stack trace in text format. You can send them to a logger, to your sysadmin in an email alert, or whatever you like-- because it is <b>*your*</b> error handler.</p> <p><b>WARNING! </b> <b>If you do not call </b><b>&quot;die&quot;</b><b> or </b><b>&quot;exit&quot;</b><b> at the end of your error handler,</b> <b>File::Util will NOT exit, but continue to execute.</b> When you opt to use this feature, you are fully responsible for your process' error handling and post-error execution.</p> <p>Examples using the constructor:</p>  <pre>   # step 1) define your custom error handler
   sub politician_error_handler {
      my ( $err, $stack ) = @_;
      # do stuff like ...
      $logger-&gt;debug( $stack );
      die 'We neither confirm nor deny that an IO error has happened.';
   }
   # step 2) apply your error handler
   my $ftl = File::Util-&gt;new( { onfail =&gt; \&amp;politician_error_handler } );
      -OR-
   # Define and apply your error handler in one step:
   my $ftl = File::Util-&gt;new(
      {
         onfail =&gt; sub {
            my ( $err, $stack ) = @_;
            # do stuff ...
         }
      }
   );
    </pre> <p>Examples in individual method calls:</p>  <pre>   $ftl-&gt;write_file( 'greedo' =&gt; 'try bargain' =&gt; { onfail =&gt; \&amp;shoot_first } );
   my $file_handle = $ftl-&gt;open_handle(
      '/this/might/not/work' =&gt; {
         onfail =&gt; sub {
            warn &quot;Couldn't open first choice, trying a backup plan...&quot;;
            return $ftl-&gt;open_handle( '/this/one/should/work' );
         }
      }
   );
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>When things go wrong, sometimes it's nice to get as much information as possible about the error. In &quot;File::Util&quot;, you incur no performance penalties by enabling more verbose error messages. In fact, you're encouraged to do so.</p>
<p>You can globally enable diagnostic messages (for every &quot;File::Util&quot; object you create), or on a per-object basis, or even on a per-call basis when you just want to diagnose a problem with a single method invocation. Here's how:</p>
<dl> 
<dt>Enable Diagnostics Globally</dt> 
<dd> <pre>   use File::Util qw( :diag );
    </pre> </dd> 
<dt>Enable Diagnostics Per-Object</dt> 
<dd> <pre>   my $ftl = File::Util-&gt;new( diag =&gt; 1 );
    </pre> </dd> 
<dt>Enable Diagnostics Temporarily</dt> 
<dd> <pre>   $ftl-&gt;diagnostic( 1 ); # turn diagnostic mode on
   # ... do some troubleshooting ...
   $ftl-&gt;diagnostic( 0 ); # turn diagnostic mode off
    </pre> </dd> 
<dt>Enable Diagnostics per-call</dt> 
<dd> <pre>   $ftl-&gt;load_file( 'abc.txt' =&gt; { diag =&gt; 1 } );
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p><b>Note:</b> In the past, some of the methods listed would state that they were autoloaded methods. This mechanism has been changed in favor of more modern practices, in step with the evolution of computing over the last decade since File::Util was first released.</p>
<p>Methods listed in alphabetical order.</p> <h3>&quot;atomize_path&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;atomize_path( [/file/path or file_name] )&quot;</dt> 
<dd>This method is used internally by File::Util to handle absolute filenames on different platforms in a portable manner, but it can be a useful tool for you as well. <p>This method takes a single string as its argument. The string is expected to be a fully-qualified (absolute) or relative path to a file or directory. It carefully splits the string into three parts: The root of the path, the rest of the path, and the final file/directory named in the string.</p> <p>Depending on the input, the root and/or path may be empty strings. The following table can serve as a guide in what to expect from &quot;atomize_path()&quot;</p>  <pre>   +-------------------------+----------+--------------------+----------------+
   |  INPUT                  |   ROOT   |   PATH-COMPONENT   |   FILE/DIR     |
   +-------------------------+----------+--------------------+----------------+
   |  C:\foo\bar\baz.txt     |   C:\    |   foo\bar          |   baz.txt      |
   |  /foo/bar/baz.txt       |   /      |   foo/bar          |   baz.txt      |
   |  ./a/b/c/d/e/f/g.txt    |          |   ./a/b/c/d/e/f    |   g.txt        |
   |  :a:b:c:d:e:f:g.txt     |   :      |   a:b:c:d:e:f      |   g.txt        |
   |  ../wibble/wombat.ini   |          |   ../wibble        |   wombat.ini   |
   |  ..\woot\noot.doc       |          |   ..\woot          |   noot.doc     |
   |  ../../zoot.conf        |          |   ../..            |   zoot.conf    |
   |  /root                  |   /      |                    |   root         |
   |  /etc/sudoers           |   /      |   etc              |   sudoers      |
   |  /                      |   /      |                    |                |
   |  D:\                    |   D:\    |                    |                |
   |  D:\autorun.inf         |   D:\    |                    |   autorun.inf  |
   +-------------------------+----------+--------------------+----------------+
    </pre> </dd>
</dl> <h3>&quot;bitmask&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;bitmask( [file name] )&quot;</dt> 
<dd>Gets the bitmask of the named file, provided the file exists. If the file exists and is accessible, the bitmask of the named file is returned in four digit octal notation e.g.- 0644. Otherwise, returns &quot;undef&quot; if the file does <i>not</i> exist or could not be accessed.</dd>
</dl> <h3>&quot;can_flock&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;can_flock&quot;</dt> 
<dd>Returns 1 if the current system claims to support &quot;flock()&quot; <i>and</i> if the Perl process can successfully call it. <i>(see &quot;flock&quot; in perlfunc.)</i> Unless both of these conditions are true, a zero value (0) is returned. This is a constant method. It accepts no arguments and will always return the same value for the system on which it is executed. <p><b>Note:</b> Perl tries to support or emulate flock whenever it can via available system calls, namely &quot;flock&quot;; &quot;lockf&quot;; or with &quot;fcntl&quot;.</p> </dd>
</dl> <h3>&quot;created&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;created( [file name] )&quot;</dt> 
<dd>Returns the time of creation for the named file in non-leap seconds since whatever your system considers to be the epoch. Suitable for feeding to Perl's built-in functions &quot;gmtime&quot; and &quot;localtime&quot;. <i>(see &quot;time&quot; in perlfunc.)</i></dd>
</dl> <h3>&quot;diagnostic&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;diagnostic( [true / false value] )&quot;</dt> 
<dd>When called without any arguments, this method returns a true or false value to reflect the current setting for the use of diagnostic (verbose) error messages when a File::Util object encounters errors. <p>When called with a true or false value as its single argument, this tells the File::Util object whether or not it should enable diagnostic error messages in the event of a failure. A true value indicates that the File::Util object will enable diagnostic mode, and a false value indicates that it will not. The default setting for &quot;diagnostic()&quot; is 0 (NOT enabled.)</p> <p><i>see also DIAGNOSTICS</i></p> </dd>
</dl> <h3>&quot;default_path&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;default_path( [string, string] )&quot;</dt> 
<dd>The second string argument is optional. <p>Works just like &quot;strict_path&quot;, except that instead of returning &quot;undef&quot; when the argument passed in doesn't look like a path, it will return a default string instead. The default string returned will either be the built-in default path, or the string you specify as a second argument to this method.</p> <p>The default string returned by this method is '.' . SL <i>(see SL)</i></p> <p>This means that on windows, the built-in default would be &quot;.\&quot; whereas on a POSIX-compliant system (Linux, UNIX, Mac, etc) you would get &quot;./&quot;</p> <p><i>see also strict_path)</i></p> </dd>
</dl> <h3>&quot;ebcdic&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;ebcdic&quot;</dt> 
<dd>Returns 1 if the machine on which the code is running uses EBCDIC, or returns 0 if not. <i>(see perlebcdic.)</i> This is a constant method. It accepts no arguments and will always return the same value for the system on which it is executed.</dd>
</dl> <h3>&quot;escape_filename&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;escape_filename( [string], [escape char] )&quot;</dt> 
<dd>Returns it's argument in an escaped form that is suitable for use as a filename. Illegal characters (i.e.- any type of newline character, tab, vtab, and the following &quot;/ | * &quot; ? &lt; : &gt; \&quot;), are replaced with [escape char] or &quot;<b>_</b>&quot; if no [escape char] is specified. Returns an empty string if no arguments are provided.</dd>
</dl> <h3>&quot;existent&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;existent( [file name] )&quot;</dt> 
<dd>Returns 1 if the named file (or directory) exists. Otherwise a value of undef is returned. <p>This works the same as Perl's built-in &quot;-e&quot; file test operator, <i>(see &quot;-X&quot; in perlfunc)</i>, it's just easier for some people to remember.</p> </dd>
</dl> <h3>&quot;file_type&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;file_type( [file name] )&quot;</dt> 
<dd>Returns a list of keywords corresponding to each of Perl's built in file tests (those specific to file types) for which the named file returns true. <i>(see &quot;-X&quot; in perlfunc.)</i> <p>The keywords and their definitions appear below; the order of keywords returned is the same as the order in which the are listed here:</p> </dd>
</dl> <dl> 
<dt>&quot;PLAIN File is a plain file.&quot;</dt> 
 
<dt>&quot;TEXT File is a text file.&quot;</dt> 
 
<dt>&quot;BINARY File is a binary file.&quot;</dt> 
 
<dt>&quot;DIRECTORY File is a directory.&quot;</dt> 
 
<dt>&quot;SYMLINK File is a symbolic link.&quot;</dt> 
 
<dt>&quot;PIPE File is a named pipe (FIFO).&quot;</dt> 
 
<dt>&quot;SOCKET File is a socket.&quot;</dt> 
 
<dt>&quot;BLOCK File is a block special file.&quot;</dt> 
 
<dt>&quot;CHARACTER File is a character special file.&quot;</dt> 

</dl>  <h3>&quot;flock_rules&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;flock_rules( [keyword list] )&quot;</dt> 
<dd>Sets I/O race condition policy, or tells File::Util how it should handle race conditions created when a file can't be locked because it is already locked somewhere else (usually by another process). <p>An empty call to this method returns a list of keywords representing the rules that are currently in effect for the object.</p> <p>Otherwise, a call should include a list containing your chosen directive keywords in order of precedence. The rules will be applied in cascading order when a File::Util object attempts to lock a file, so if the actions specified by the first rule don't result in success, the second rule is applied, and so on.</p> <p>This setting can be dynamically changed at any point in your code by calling this method as desired.</p> <p><b>The default behavior of File::Util is to try and obtain an exclusive lock</b> <b>on all file opens (if supported by your operating system). If a lock cannot</b> <b>be obtained, File::Util will throw an exception and exit.</b></p> <p>If you want to change that behavior, this method is the way to do it. One common situation is for someone to want their code to first try for a lock, and failing that, to wait until one can be obtained. If that's what you want, see the examples after the keywords list below.</p> <p>Recognized keywords:</p> </dd>
</dl> <dl> 
<dt>&quot;NOBLOCKEX&quot;</dt> 
<dd>tries to get an exclusive lock on the file without blocking (waiting)</dd> 
<dt>&quot;NOBLOCKSH&quot;</dt> 
<dd>tries to get a shared lock on the file without blocking</dd> 
<dt>&quot;BLOCKEX&quot;</dt> 
<dd>waits to get an exclusive lock</dd> 
<dt>&quot;BLOCKSH&quot;</dt> 
<dd>waits to get a shared lock</dd> 
<dt>&quot;FAIL&quot;</dt> 
<dd>dies with stack trace</dd> 
<dt>&quot;WARN&quot;</dt> 
<dd><b>warn()</b>s about the error and returns undef</dd> 
<dt>&quot;IGNORE&quot;</dt> 
<dd>ignores the failure to get an exclusive lock</dd> 
<dt>&quot;UNDEF&quot;</dt> 
<dd>returns undef</dd> 
<dt>&quot;ZERO&quot;</dt> 
<dd>returns 0</dd>
</dl> <p>Examples:</p>
<dl> 
<dt>ex- &quot;flock_rules( qw( NOBLOCKEX FAIL ) );&quot;</dt> 
<dd>This is the default policy. When in effect, the File::Util object will first attempt to get a non-blocking exclusive lock on the file. If that attempt fails the File::Util object will call <b>die()</b> with an error.</dd> 
<dt>ex- &quot;flock_rules( qw( NOBLOCKEX BLOCKEX FAIL ) );&quot;</dt> 
<dd>The File::Util object will first attempt to get a non-blocking exclusive lock on the file. If that attempt fails it falls back to the second policy rule &quot;BLOCKEX&quot; and tries again to get an exclusive lock on the file, but this time by blocking (waiting for its turn). If that second attempt fails, the File::Util object will fail with an error.</dd> 
<dt>ex- &quot;flock_rules( qw( BLOCKEX IGNORE ) );&quot;</dt> 
<dd>The File::Util object will first attempt to get a file non-blocking lock on the file. If that attempt fails it will ignore the error, and go on to open the file anyway and no failures or warnings will occur.</dd>
</dl>  <h3>&quot;is_bin&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;is_bin( [file name] )&quot;</dt> 
<dd>Returns 1 if the named file (or directory) exists. Otherwise a value of undef is returned, indicating that the named file either does not exist or is of another file type. <p>This works the same as Perl's built-in &quot;-B&quot; file test operator, <i>(see &quot;-X&quot; in perlfunc)</i>, it's just easier for some people to remember.</p> </dd>
</dl> <h3>&quot;is_readable&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;is_readable( [file name] )&quot;</dt> 
<dd>Returns 1 if the named file (or directory) is <b>readable</b> by your program according to the applied permissions of the file system on which the file resides. Otherwise a value of undef is returned. <p>This works the same as Perl's built-in &quot;-r&quot; file test operator, <i>(see &quot;-X&quot; in perlfunc)</i>, it's just easier for some people to remember.</p> </dd>
</dl> <h3>&quot;is_writable&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;is_writable( [file name] )&quot;</dt> 
<dd>Returns 1 if the named file (or directory) is <b>writable</b> by your program according to the applied permissions of the file system on which the file resides. Otherwise a value of undef is returned. <p>This works the same as Perl's built-in &quot;-w&quot; file test operator, <i>(see &quot;-X&quot; in perlfunc)</i>, it's just easier for some people to remember.</p> </dd>
</dl> <h3>&quot;last_access&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;last_access( [file name] )&quot;</dt> 
<dd>Returns the last accessed time for the named file in non-leap seconds since whatever your system considers to be the epoch. Suitable for feeding to Perl's built-in functions &quot;gmtime&quot; and &quot;localtime&quot;. <i>(see &quot;time&quot; in perlfunc.)</i></dd>
</dl> <h3>&quot;last_changed&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;last_changed( [file name] )&quot;</dt> 
<dd>Returns the inode change time for the named file in non-leap seconds since whatever your system considers to be the epoch. Suitable for feeding to Perl's built-in functions &quot;gmtime&quot; and &quot;localtime&quot;. <i>(see &quot;time&quot; in perlfunc.)</i></dd>
</dl> <h3>&quot;last_modified&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;last_modified( [file name] )&quot;</dt> 
<dd>Returns the last modified time for the named file in non-leap seconds since whatever your system considers to be the epoch. Suitable for feeding to Perl's built-in functions &quot;gmtime&quot; and &quot;localtime&quot;. <i>(see &quot;time&quot; in perlfunc.)</i></dd>
</dl> <h3>&quot;line_count&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;line_count( [file name] )&quot;</dt> 
<dd>Returns the number of lines in the named file. Fails with an error if the named file does not exist.</dd>
</dl> <h3>&quot;list_dir&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;list_dir( [directory name] =&gt; { option =&gt; value, ... } )&quot;</dt> 
<dd>Returns all file names in the specified directory, sorted in alphabetical order. Fails with an error if no such directory is found, or if the directory is inaccessible. <p>Note that this is one of File::Util's most robust methods, and can be very useful. It can be used as a higher order function (accepting callback subrefs), and can be used for advanced pattern matching against files. It can also return a hierarchical data structure of the file tree you ask it to walk.</p> <p>See the File::Util::Manual::Examples for several useful ways to use &quot;list_dir()&quot;.</p> <p>Syntax example to recursively return a list of subdirectories in directory &quot;dir_name&quot;:</p>  <pre>   my @dirs = $f-&gt;list_dir( 'dir_name' =&gt; { dirs_only =&gt; 1, recurse =&gt; 1 } );
    </pre> </dd>
</dl> <dl> 
<dt><b>Options accepted by </b><b>&quot;list_dir()&quot;</b><b></b></dt> 

</dl> <dl> 
<dt>&quot;callback =&gt; subroutine reference&quot;</dt> 
<dd>&quot;list_dir()&quot; can accept references to subroutines of your own. If you pass it a code reference using this option, File::Util will execute your code every time <b>list_dir()</b> enters a directory. This is particularly useful when combined with the &quot;recurse&quot; option which is explained below. <p>When you create a callback function, the File::Util will pass it four arguments in this order: The name of the current directory, a reference to a list of subdirectories in the current directory, a reference to a list of files in the current directory, and the depth (positive integer) relative to the directory you provided as your first argument to &quot;list_dir()&quot;. <i>This means if you pass in a path such as</i> &quot;/var/tmp&quot;, <i>that &quot;/var/tmp&quot; is at a depth of 0, &quot;/var/tmp/foo&quot; is 1 deep, and so on</i> <i>down through the &quot;/var/tmp&quot; directory.</i></p> <p>Remember that the code in your callback gets executed in real time, <i>as </i><b><i>list_dir()</i></b><i> is walking the directory tree</i>. Consider this example:</p>  <pre>   # Define a subroutine to print the byte size and depth of all files in a
   # directory, designed to be used as a callback function to list_dir()
   sub filesize {
      my ( $selfdir, $subdirs, $files, $depth ) = @_;
      print &quot;$_ | &quot; . ( -s $_ ) . &quot; | $depth levels deep\n&quot; for @$files;
   }
   # Now list directory recursively, invoking the callback on every recursion
   $f-&gt;list_dir( './droids' =&gt; { recurse =&gt; 1, callback =&gt; \&amp;filesize } );
   # Output would look something like
   #
   #   ./droids/by-owner/luke/R2.spec | 1024 | 3 deep
   #   ./droids/by-owner/luke/C2P0.spec | 2048 | 3 deep
   #   ./droids/by-boss/dooku/Grievous.spec | 4096 | 3 deep
   #   ./droids/by-series/imperial/sentries/R5.spec | 1024 | 4 deep
   #
   # Depth breakdown
   #
   #    level 0 =&gt; ./droids/
   #    level 1 =&gt; ./droids/by-owner/
   #    level 1 =&gt; ./droids/by-boss/
   #    level 1 =&gt; ./droids/by-series/
   #    level 2 =&gt; ./droids/by-owner/luke/
   #    level 2 =&gt; ./droids/by-boss/dooku/
   #    level 2 =&gt; ./droids/by-series/imperial/
   #    level 3 =&gt; ./droids/by-series/imperial/sentries/
    </pre> <p>Another way to use callbacks is in combination with closures, to &quot;close around&quot; a variable or variables defined in the same scope as the callback. A demonstration of this technique is shown below:</p>  <pre>   {
      my $size_total;
      my $dir = 'C:\Users\superman\projects\scripts_and_binaries';
      # how many total bytes are in all of the executable files in $dir
      $f-&gt;list_dir(
         $dir =&gt; {
            callback =&gt; sub {
               my ( $selfdir, $subdirs, $files, $depth ) = @_;
               $size_total += -s $_ for grep { -B $_ } @$files;
            }
         }
      );
      print &quot;There's $size_total bytes of binary files in my projects dir.&quot;;
   }
    </pre> </dd> 
<dt>&quot;d_callback =&gt; subroutine reference&quot;</dt> 
<dd>A &quot;d_callback&quot; is just like a &quot;callback&quot;, except it is only executed on directories encountered in the file tree, not files, and its input is slightly different. @_ is comprised of (in order) the name of the current directory, a reference to a list of all subdirectories in that directory, and the depth (positive integer) relative to the <b>top level</b> directory in the path you provided as your first argument to &quot;list_dir&quot;.</dd> 
<dt>&quot;f_callback =&gt; subroutine reference&quot;</dt> 
<dd>Similarly an &quot;f_callback&quot; is just like a &quot;callback&quot;, except it is only concerned with files encountered in the file tree, not directories. It's input is also slightly different. @_ is comprised of (in order) the name of the current directory, a reference to a list of all files present in that directory, and the depth (positive integer) relative to the <b>top level</b> directory in the path you provided as your first argument to &quot;list_dir&quot;.</dd> 
<dt>&quot;dirs_only =&gt; boolean&quot;</dt> 
<dd>return only directory contents which are also directories</dd> 
<dt>&quot;files_only =&gt; boolean&quot;</dt> 
<dd>return only directory contents which are files</dd> 
<dt>&quot;max_depth =&gt; positive integer&quot;</dt> 
<dd>Works just like the &quot;-maxdepth&quot; flag in the GNU find command. This option tells &quot;list_dir()&quot; to limit results to directories at no more than the maximum depth you specify. This only works in tandem with the &quot;recurse&quot; option (or the &quot;recurse_fast&quot; option which is similar). <p>For compatibility reasons, you can use &quot;&quot;maxdepth&quot;&quot; without the underscore instead, and get the same functionality.</p> </dd> 
<dt>&quot;no_fsdots =&gt; boolean&quot;</dt> 
<dd>do not include &quot;.&quot; and &quot;..&quot; in the list of directory contents returned</dd> 
<dt>&quot;abort_depth =&gt; positive integer&quot;</dt> 
<dd>Override the global limit on abort_depth recursions for directory listings, on a per-listing basis with this option. Just like the main &quot;abort_depth()&quot; object method, this option takes a positive integer. The default is 1000. Sometimes it is useful to increase this number by quite a lot when walking directories with callbacks.</dd> 
<dt>&quot;with_paths =&gt; boolean&quot;</dt> 
<dd>Return results with the preceding file paths intact, relative to the directory named in the call.</dd> 
<dt>&quot;recurse =&gt; boolean&quot;</dt> 
<dd>Recurse into subdirectories. In other words, open up subdirectories and continue to descend into the directory tree either as far as it goes, or until the &quot;abort_depth&quot; limit is reached. <i>See </i><b><i>abort_depth()</i></b><i></i></dd> 
<dt>&quot;recurse_fast =&gt; boolean&quot;</dt> 
<dd>Recurse into subdirectories, without checking for filesystem loops. This works exactly like the &quot;recurse&quot; option, except it turns off internal checking for duplicate inodes while descending through a file tree. <p>You get a performance boost at the sacrifice of a little &quot;safety checking&quot;.</p> <p>The bigger your file tree, the more performance gains you see.</p> <p>This option has no effect on Windows. <i>(see perldoc -f stat)</i></p> </dd> 
<dt>&quot;dirs_as_ref =&gt; boolean&quot;</dt> 
<dd>When returning directory listing, include first a reference to the list of subdirectories found, followed by anything else returned by the call.</dd> 
<dt>&quot;files_as_ref =&gt; boolean&quot;</dt> 
<dd>When returning directory listing, include last a reference to the list of files found, preceded by a list of subdirectories found (or preceded by a list reference to subdirectories found if &quot;dirs_as_ref&quot; was also used).</dd> 
<dt>&quot;as_ref =&gt; boolean&quot;</dt> 
<dd>Return a pair list references: the first is a reference to any subdirectories found by the call, the second is a reference to any files found by the call.</dd> 
<dt>&quot;sl_after_dirs =&gt; boolean&quot;</dt> 
<dd>Append a directory separator (&quot;/, &quot;\&quot;, or &quot;:&quot; depending on your system) to all directories found by the call. Useful in visual displays for quick differentiation between subdirectories and files.</dd> 
<dt>&quot;ignore_case =&gt; boolean&quot;</dt> 
<dd>Return items in a case-insensitive alphabetic sort order, as opposed to the default. <p>**By default, items returned by the call to this method are alphabetically sorted in a case-insensitive manner, such that &quot;Zoo.txt&quot; comes before &quot;alligator.txt&quot;. This is also the way files are listed at the system level on most operating systems.</p> <p>However, if you'd like the directory contents returned by this method to be sorted without regard to case, use this option. That way, &quot;alligator.txt&quot; will come before &quot;Zoo.txt&quot;.</p> </dd> 
<dt>&quot;count_only =&gt; boolean&quot;</dt> 
<dd>Returns a single value: an integer reflecting the number of items found in the directory after applying any filter criteria that may also have been specified by other options (i.e.- &quot;dirs_only&quot;, &quot;recurse&quot;, etc.)</dd> 
<dt>&quot;as_tree =&gt; boolean&quot;</dt> 
<dd>Returns a hierarchical data structure (hashref) of the file tree in the directory you specify as the first argument to &quot;list_dir()&quot;. Use in combination with other options to get the exact results you want in the data structure. <p>*Note: When using this option, the &quot;files_only&quot; and &quot;dirs_only&quot; options are ignored, but you can still specify things like a &quot;max_depth&quot; argument, however. Note also that you need to specifically call this with the &quot;recurse&quot; or &quot;recurse_fast&quot; option or you will only get a single-level tree structure.</p> <p>One quick example:</p>  <pre>   my $tree = $ftl-&gt;list_dir(
      '/tmp' =&gt; {
         as_tree  =&gt; 1,
         recurse  =&gt; 1,
      }
   );
   # output would look something like this if you Data::Dumper'd it
   {
     '/' =&gt; {
              '_DIR_PARENT_' =&gt; undef,
              '_DIR_SELF_' =&gt; '/',
              'tmp' =&gt; {
                         '_DIR_PARENT_' =&gt; '/',
                         '_DIR_SELF_' =&gt; '/tmp',
                         'hJMOsoGuEb' =&gt; {
                                           '_DIR_PARENT_' =&gt; '/tmp',
                                           '_DIR_SELF_' =&gt; '/tmp/hJMOsoGuEb',
                                           'a.txt' =&gt; '/tmp/hJMOsoGuEb/a.txt',
                                           'b.log' =&gt; '/tmp/hJMOsoGuEb/b.log',
                                           'c.ini' =&gt; '/tmp/hJMOsoGuEb/c.ini',
                                           'd.bat' =&gt; '/tmp/hJMOsoGuEb/d.bat',
                                           'e.sh' =&gt; '/tmp/hJMOsoGuEb/e.sh',
                                           'f.conf' =&gt; '/tmp/hJMOsoGuEb/f.conf',
                                           'g.bin' =&gt; '/tmp/hJMOsoGuEb/g.bin',
                                           'h.rc' =&gt; '/tmp/hJMOsoGuEb/h.rc',
                                         }
                       }
            }
   }
    </pre> <p>When using this option, the hashref you get back will have certain metadata entries at each level of the hierarchy, namely there will be two special keys: &quot;_DIR_SELF&quot;, and &quot;_DIR_PARENT_&quot;. Their values will be the name of the directory itself, and the name of its parent, respectively.</p> <p>That metadata can be extremely helpful when iterating over and parsing the hashref later on, but if you don't want the metadata, include the &quot;dirmeta&quot; option and set it to a zero (false) value as shown below:</p>  <pre>   my $tree = $ftl-&gt;list_dir(
      '/some/dir' =&gt; {
         as_tree  =&gt; 1,
         recurse  =&gt; 1,
         dirmeta  =&gt; 0,
      }
   );
    </pre> <p>**Remember: the &quot;as_tree&quot; doesn't recurse into subdirectories unless you tell it to with &quot;recurse =&gt; 1&quot;</p> </dd>
</dl> 
<dl> 
<dt><b>Filtering and Matching with </b><b>&quot;list_dir()&quot;</b><b></b></dt> 
<dd>&quot;list_dir()&quot; can use Perl Regular Expressions to match against and thereby filter the results it returns. It can match based on file name, directory name, the path preceding results, and the parent directory of results. The matching arguments you use must be real regular expression references as shown (i.e.- NOT strings). <p>Regular expressions can be provided as a single argument value, or a specifically crafted hashref designating a list of patterns to match against in either an &quot;or&quot; manner, or an &quot;and&quot;ed cumulative manner.</p> <p>Some short examples of proper syntax will be provided after the list of matching options below.</p> <p><i>**If you experience a big slowdown in directory listings while</i> <i>using regular expressions, check to make sure your regular expressions are</i> <i>properly written and optimized. In general, directory listings should</i> <i>not be slow or resource-intensive. Badly-written regular expressions will</i> <i>result in considerable slowdowns and bottlenecks in any application.</i></p> </dd>
</dl> <dl> 
<dt>&quot;files_match =&gt; qr/regexp/&quot;</dt> 
 
<dt><i>OR:</i> &quot;files_match =&gt; { and/or =&gt; [ qr/listref of/, qr/regexps/ ] }&quot;</dt> 
<dd>Return only file names matching the regex(es). Preceding directories are included in the results; for technical reasons they are not excluded (if they were excluded, &quot;list_dir()&quot; would not be able to &quot;cascade&quot; or recurse into subdirectories in search of matching files. <p>Use the &quot;files_only&quot; option in combination with this matching parameter to exclude the preceding directory names.</p> </dd> 
<dt>&quot;dirs_match =&gt; qr/regexp/&quot;</dt> 
 
<dt><i>OR:</i> &quot;dirs_match =&gt; { and/or =&gt; [ qr/listref of/, qr/regexps/ ] }&quot;</dt> 
<dd>Return only files and subdirectory names in directories that match the regex(es) you specify. <b>BE CAREFUL</b> with this one!! It doesn't &quot;cascade&quot; the way you might expect; for technical reasons, it won't descend into directories that don't match the regex(es) you provide. For example, if you want to match a directory name that is three levels deep against a given pattern, but don't know (or don't care about) the names of the intermediate directories-- THIS IS NOT THE OPTION YOU ARE LOOKING FOR. Use the &quot;path_matches&quot; option instead. <p><b>*NOTE:</b> Bear in mind that just because you tell &quot;list_dir()&quot; to match each directory against the regex(es) you specify here, that doesn't mean you are telling it to only show directories in its results. You will get file names in matching directories included in the results as well, unless you combine this with the &quot;dirs_only&quot; option.</p> </dd> 
<dt>&quot;path_matches =&gt; qr/regexp/&quot;</dt> 
 
<dt><i>OR:</i> &quot;path_matches =&gt; { and/or =&gt; [ qr/listref of/, qr/regexps/ ] }&quot;</dt> 
<dd>Return only files and subdirectory names with preceding paths that match the regex(es) you specify.</dd> 
<dt>&quot;parent_matches =&gt; qr/regexp reference/&quot;</dt> 
 
<dt><i>OR:</i> &quot;parent_matches =&gt; { and/or =&gt; [ qr/listref of/, qr/regexps/ ] }&quot;</dt> 
<dd>Return only files and subdirectory names whose parent directory matches the regex(es) you specify.</dd>
</dl> 
<dl> 
<dt>Examples of matching and filtering results in &quot;listdir()&quot;</dt> 
<dd>Single-argument matching examples  <pre>   my @files = $f-&gt;list_dir(
      '../notes' =&gt; { files_match =&gt; qr/\.txt$/i, files_only =&gt; 1 }
   );
   my @dirs = $f-&gt;list_dir(
      '/var' =&gt; {
         dirs_match =&gt; qr/log|spool/i,
         recurse =&gt; 1,
         dirs_only =&gt; 1,
      }
   );
   my @dirs = $f-&gt;list_dir(
      '/home' =&gt; {
         path_matches =&gt; qr/Desktop/,
         recurse =&gt; 1,
         dirs_only =&gt; 1,
      }
   );
   my @files = $f-&gt;list_dir(
      '/home/tommy/projects' =&gt; {
         parent_matches =&gt; qr/^\.git$/,
         recurse =&gt; 1,
      }
   );
    </pre> <p>A multiple-argument matching examples with <b>OR</b></p>  <pre>   my @files = $f-&gt;list_dir(
      'C:\Users\Billy G' =&gt; {
         parent_matches =&gt; { or =&gt; [ qr/Desktop/, qr/Pictures/ ] }
         recurse =&gt; 1,
      }
   );
   # ... same concepts apply to &quot;files_match&quot;, &quot;dirs_match&quot;,
   #     and &quot;parent_matches&quot; filtering
    </pre> <p>Multiple-argument matching examples with <b>AND</b></p>  <pre>   my @files = $f-&gt;list_dir(
      '/home/leia' =&gt; {
         parent_matches =&gt; { and =&gt; [ qr/Anakin/, qr/Amidala/ ] }
         recurse =&gt; 1,
      }
   );
   my @files = $f-&gt;list_dir(
      '/home/mace' =&gt; {
         path_matches =&gt; { and =&gt; [ qr/^(?!.*dark.side)/i, qr/[Ff]orce/ ] }
         recurse =&gt; 1,
      }
   );
   # ... same concepts apply to &quot;files_match&quot; and &quot;dirs_match&quot; filtering
    </pre> <p><b>**When you specify regexes for more than one filter type parameter</b>, the patterns are <i>AND'ed</i> together, as you'd expect, and all matching criteria must be satisfied for a successful overall match.</p>  <pre>   my @files = $f-&gt;list_dir(
      '/var' =&gt; {
         dirs_match     =&gt; { or =&gt; [ qr/^log$/,   qr/^lib$/    ] },
         files_match    =&gt; { or =&gt; [ qr/^syslog/, qr/\.isam$/i ] },
         parent_matches =&gt; qr/[[:alpha:]]+/
         path_matches   =&gt; qr/^(?!.*home)/,
         recurse     =&gt; 1,
         files_only  =&gt; 1,
      }
    </pre> <p><b>Negative matches</b> (when you want to NOT match something) - use Perl!</p> <p>As shown in the File::Util::Manual::Examples, Perl already provides support for negated matching in the form of &quot;zero-width negative assertions&quot;. (See perlre for details on how they work). Use syntax like the regular expressions below to match anything that is NOT part of the subpattern.</p>  <pre>   # match all files with names that do NOT contain &quot;apple&quot; (case sensitive)
   my @no_apples = $f-&gt;list_dir(
      'Pictures/fruit' =&gt; { files_match =&gt; qr/^(?!.*apple)/ }
   );
   # match all files that that do NOT end in *.mp3 (case INsensitive)
   # also, don't match files that end in *.wav either
   my @no_music = $f-&gt;list_dir(
      '/opt/music' =&gt; {
         files_match =&gt; { and =&gt; [ qr/^(?!.*mp3$)/i, qr/^(?!.*wav$)/i ]
      }
   );
    </pre> </dd>
</dl>  <h3>&quot;load_dir&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;load_dir( [directory name] =&gt; { options } )&quot;</dt> 
<dd>Returns a data structure containing the contents of each file present in the named directory. <p>The type of data structure returned is determined by the optional data-type option parameter. Only one option at a time may be used for a given call to this method. Recognized options are listed below.</p>  <pre>   my $files_hash_ref = $f-&gt;load_dir( $dirname ); # default (hashref)
      -OR-
   my $files_list_ref = $f-&gt;load_dir( $dirname =&gt; { as_listref =&gt; 1 } );
      -OR-
   my @files = $f-&gt;load_dir( $dirname =&gt; { as_list =&gt; 1 } );
    </pre> </dd>
</dl> <dl> 
<dt><b>Options accepted by </b><b>&quot;load_dir()&quot;</b><b></b></dt> 

</dl> <dl> 
<dt>&quot;as_hashref =&gt; boolean&quot; *(default)</dt> 
<dd>Implicit. If no option is passed in, the default behavior is to return a reference to an anonymous hash whose keys are the names of each file in the specified directory; the hash values for contain the contents of the file represented by its corresponding key.</dd> 
<dt>&quot;as_list =&gt; boolean&quot;</dt> 
<dd>Causes the method to return a list comprised of the contents loaded from each file (in case-sensitive order) located in the named directory. <p>This is useful in situations where you don't care what the filenames were and you just want a list of file contents.</p> </dd> 
<dt>&quot;as_listref =&gt; boolean&quot;</dt> 
<dd>Same as above, except an array reference to the list of items is returned rather than the list itself. This is more efficient than the above, particularly when dealing with large lists.</dd>
</dl> <p>&quot;load_dir()&quot; does not recurse or accept matching parameters, etc. It's an effective tool for loading up things like a directory of template files on a web server, or to store binary data streams in memory. Use it however you like.</p>
<p>However, if you do want to load files into a hashref/listref or array while using the advanced features of &quot;list_dir()&quot;, just use list_dir to return the files and map the contents into your variable:</p>

<pre>   my $hash_ref = {};
   %$hash_ref = map { $_ =&gt; $ftl-&gt;load_file( $_ ) }
                $ftl-&gt;list_dir( $dir_name =&gt; { advanced options... } );
</pre> <p><b>Note:</b> This method does not distinguish between plain files and other file types such as binaries, FIFOs, sockets, etc.</p>
<p>Restrictions imposed by the current &quot;read limit&quot; <i>(see the </i><b><i>read_limit()</i></b><i>) entry below</i> will be applied to the individual files opened by this method as well. Adjust the read limit as necessary.</p>
<p>Example usage:</p>

<pre>   my $templates = $f-&gt;load_dir( 'templates/stock-ticker' );
</pre>
<p>The above code creates an anonymous hash reference that is stored in the variable named &quot;$files&quot;. The keys and values of the hash referenced by &quot;$files&quot; would resemble those of the following code snippet (given that the files in the named directory were the files 'a.txt', 'b.html', 'c.dat', and 'd.conf')</p>

<pre>   my $files =
      {
         'a.txt'  =&gt; 'the contents of file a.txt',
         'b.html' =&gt; 'the contents of file b.html',
         'c.dat'  =&gt; 'the contents of file c.dat',
         'd.conf' =&gt; 'the contents of file d.conf',
      };
</pre> <h3>&quot;load_file&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;load_file( [file name] =&gt; { options } )&quot;</dt> 
 
<dt><i>OR:</i> &quot;load_file( file_handle =&gt; [file handle reference] =&gt; { options } )&quot;</dt> 
<dd>If [file name] is passed, returns the contents of [file name] in a string. If a [file handle reference] is passed instead, the filehandle will be &quot;CORE::read()&quot; and the data obtained by the read will be returned in a string. <p>If you desire the contents of the file (or file handle data) in a list of lines instead of a single string, this can be accomplished through the use of the &quot;as_lines&quot; option (see below).</p> </dd>
</dl> <dl> 
<dt><b>Options accepted by </b><b>&quot;load_file()&quot;</b><b></b></dt> 

</dl> <dl> 
<dt>&quot;as_lines =&gt; boolean&quot;</dt> 
<dd>If this option is enabled then your call to &quot;load_file&quot; will return a list of strings, each one of which is a line as it was read from the file [file name]. The lines are returned in the order they are read, from the beginning of the file to the end. <p>This is not the default behavior. The default behavior is for &quot;load_file&quot; to return a single string containing the entire contents of the file.</p> </dd> 
<dt>&quot;no_lock =&gt; boolean&quot;</dt> 
<dd>By default this method will attempt to get a lock on the file while it is being read, following whatever rules are in place for the flock policy established either by default (implicitly) or changed by you in a call to <b>File::Util::flock_rules()</b> <i>(see the </i><b><i>flock_rules()</i></b><i>) entry below</i>. <p>This method will not try to get a lock on the file if the File::Util object was created with the option &quot;no_lock&quot; or if the method was called with the option &quot;no_lock&quot;.</p> <p>This method will automatically call <b>binmode()</b> on binary files for you. If you pass in a filehandle instead of a file name you do not get this automatic check performed for you. In such a case, you'll have to call <b>binmode()</b> on the filehandle yourself. Once you pass a filehandle to this method it has no way of telling if the file opened to that filehandle is binary or not.</p> </dd> 
<dt>&quot;binmode =&gt; [ boolean or 'utf8' ]&quot;</dt> 
<dd>Tell File::Util to read the file in binmode (if set to a true boolean: <b></b><b>1</b><b></b>), or to read the file as UTF-8 encoded data, specify a value of <b></b><b>&quot;utf8&quot;</b><b></b> to this option. <i>(see &quot;binmode&quot; in perlfunc)</i>. <p>You need Perl 5.8 or better to use 'utf8' or your program will fail with an error message.</p> <p>Example Usage:</p>  <pre>   my $encoded_data = $ftl-&gt;load_file( 'encoded.txt' =&gt; { binmode =&gt; 'utf8' } );
    </pre> </dd> 
<dt>&quot;read_limit =&gt; positive integer&quot;</dt> 
<dd>Override the global read limit setting for the File::Util object you are working with, on a one time basis. By specifying a this option with a positive integer value (representing the maximum number of bytes to allow for your &quot;load_file()&quot; call), you are telling &quot;load_file()&quot; to ignore the global/default setting for <i>just that call</i>, and to apply your one-time limit of [ positive integer ] bytes on the file while it is read into memory. <p><b>Notes:</b> This method does not distinguish between plain files and other file types such as binaries, FIFOs, sockets, etc.</p> <p>Restrictions imposed by the current &quot;read limit&quot; <i>(see the </i><b><i>read_limit()</i></b><i>) entry below</i> will be applied to the files opened by this method. Adjust the read limit as necessary either by overriding (using the 'read_limit' option above), or by adjusting the global value for your File::Util object with the provided <b>read_limit()</b> object method.</p> </dd>
</dl>   <h3>&quot;make_dir&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;make_dir( [new directory name], [bitmask] =&gt; { options } )&quot;</dt> 
<dd>Attempts to create (recursively) a directory as [new directory name] with the [bitmask] provided. The bitmask is an optional argument and defaults to oct 777, <b>combined with the current user's umask</b>. If specified, the bitmask must be supplied in the form required by the native perl umask function (as an octal number). <i>see &quot;umask&quot; in perlfunc</i> for more information about the format of the bitmask argument. <p>As mentioned above, the recursive creation of directories is transparently handled for you. This means that if the name of the directory you pass in contains a parent directory that does not exist, the parent directory(ies) will be created for you automatically and silently in order to create the final directory in the [new directory name].</p> <p>Simply put, if [new directory] is &quot;/path/to/directory&quot; and the directory &quot;/path/to&quot; does not exist, the directory &quot;/path/to&quot; will be created and the &quot;/path/to/directory&quot; directory will be created thereafter. All directories created will be created with the [bitmask] you specify, or with the default of oct 777, <b>combined with the current user's umask</b>.</p> <p>Upon successful creation of the [new directory name], the [new directory name] is returned to the caller.</p> </dd>
</dl> <dl> 
<dt><b>Options accepted by </b><b>&quot;make_dir()&quot;</b><b></b></dt> 

</dl> <dl> 
<dt>&quot;if_not_exists =&gt; boolean&quot;</dt> 
<dd>Example:  <pre>   $f-&gt;make_dir( '/home/jspice' =&gt; oct 755 =&gt; { if_not_exists =&gt; 1 } );
    </pre> <p>If this option is enabled then make_dir will not attempt to create the directory if it already exists. Rather it will return the name of the directory as it normally would if the directory did not exist previous to calling this method.</p> <p>If a call to this method is made without the &quot;if_not_exists&quot; option and the directory specified as [new directory name] does in fact exist, an error will result as it is impossible to create a directory that already exists.</p> </dd>
</dl>   <h3>&quot;abort_depth&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;abort_depth( [positive integer] )&quot;</dt> 
<dd>When called without any arguments, this method returns an integer reflecting the current number of times the File::Util object will dive into the subdirectories it discovers when recursively listing directory contents from a call to &quot;File::Util::list_dir()&quot;. The default is 1000. If the number is exceeded, the File::Util object will fail with an error. <p>When called with an argument, it sets the maximum number of times a File::Util object will recurse into subdirectories before failing with an error message.</p> <p>This method can only be called with a numeric integer value. Passing a bad argument to this method will cause it to fail with an error.</p> <p><i>(see also: list_dir)</i></p> </dd>
</dl> <h3>&quot;needs_binmode&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;needs_binmode&quot;</dt> 
<dd>Returns 1 if the machine on which the code is running requires that &quot;binmode()&quot; <i>(a built-in function)</i> be called on open file handles, or returns 0 if not. <i>(see &quot;binmode&quot; in perlfunc.)</i> This is a constant method. It accepts no arguments and will always return the same value for the system on which it is executed.</dd>
</dl> <h3>&quot;new&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;new( { options } )&quot;</dt> 
<dd>This is the File::Util constructor method. It returns a new File::Util object reference when you call it. It recognizes various options that govern the behavior of the new File::Util object.</dd>
</dl> <dl> 
<dt><b>Parameters accepted by </b><b>&quot;new()&quot;</b><b></b></dt> 

</dl> <dl> 
<dt>&quot;use_flock =&gt; boolean&quot;</dt> 
<dd>Optionally specify this option to the &quot;File::Util::new&quot; method to instruct the new object that it should never attempt to use &quot;flock()&quot; in it's I/O operations. The default is to use &quot;flock()&quot; if available on your system. Specify this option with a true or false value ( 1 or 0 ), true to use &quot;flock()&quot;, false to not use it.</dd> 
<dt>&quot;read_limit =&gt; positive integer&quot;</dt> 
<dd>Optionally specify this option to the File::Util::new method to instruct the new object that it should never attempt to open and read in a file greater than the number of bytes you specify. This argument can only be a numeric integer value, otherwise it will be <i>silently ignored.</i> The default read limit for File::Util objects is 52428800 bytes (50 megabytes).</dd> 
<dt>&quot;abort_depth =&gt; positive integer&quot;</dt> 
<dd>Optionally specify this option to the File::Util::new method to instruct the new object to set the maximum number of times it will recurse into subdirectories while performing directory listing operations before failing with an error message. This argument can only be a numeric integer value, otherwise it will be <i>silently ignored.</i> <p><i>(see also: </i><b><i>abort_depth()</i></b><i>)</i></p> </dd> 
<dt><b></b><b>&quot;onfail =&gt; designated handler&quot;</b><b></b></dt> 
<dd>Set the <i>default</i> policy for how the new File::Util object handles fatal errors. This option takes any one of a list of predefined keywords, or a reference to a named or anonymous error handling subroutine of your own. <p>You can supply an &quot;onfail&quot; handler to nearly any function in File::Util, but when you do so for the &quot;new()&quot; constructor, you are setting the <i>default</i>.</p> <p>Acceptable values are all covered in the <b>ERROR HANDLING</b> section (above), along with proper syntax and example usage.</p> </dd>
</dl>   <h3>&quot;onfail&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;onfail( [keyword or code reference] )&quot;</dt> 
<dd>Dynamically set/change the default error handling policy for an object. <p>This works exactly the same as it does when you specify an &quot;onfail&quot; handler to the constructor method (<i>see also </i><i>&quot;new&quot;</i><i></i>).</p> <p>The syntax and keywords available to use for this method are already discussed above in the ERROR HANDLING section, so refer to that for in-depth details.</p> <p>Here are some examples:</p>  <pre>   $ftl-&gt;onfail( 'die' );
   $ftl-&gt;onfail( 'zero' );
   $ftl-&gt;onfail( 'undefined' );
   $ftl-&gt;onfail( 'message' );
   $ftl-&gt;onfail( \&amp;subroutine_reference );
   $ftl-&gt;onfail( sub { my ( $error, $stack_trace ) = @_; ... } );
    </pre> </dd>
</dl> <h3>&quot;open_handle&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;open_handle( [file name] =&gt; [mode] =&gt; { options } )&quot;</dt> 
 
<dt><i>OR:</i> &quot;open_handle( file =&gt; [file name] =&gt; mode =&gt; [mode] =&gt; { options } )&quot;</dt> 
<dd>Attempts to get a lexically scoped open file handle on [file name] in [mode] mode. Returns the file handle if successful or generates a fatal error with a diagnostic message if the operation fails. <p>You will need to remember to call &quot;close()&quot; on the filehandle yourself, at your own discretion. Leaving filehandles open is not a good practice, and is not recommended. <i>see &quot;close&quot; in perlfunc</i>).</p> <p>Once you have the file handle you would use it as you would use any file handle. Remember that unless you specifically turn file locking off when the &quot;File::Util&quot; object is created <i>(see new)</i> or by using the &quot;no_lock&quot; option when calling &quot;open_handle&quot;, that file locking is going to automagically be handled for you behind the scenes, so long as your OS supports file locking of any kind at all. Great! It's very convenient for you to not have to worry about portability in taking care of file locking between one application and the next; by using &quot;File::Util&quot; in all of them, you know that you're covered.</p> <p>A slight inconvenience for the price of a larger set of features (compare write_file to this method) <i></i><b><i>you will have to release the file lock on the open handle yourself.</i></b><i></i> &quot;File::Util&quot; can't manage it for you anymore once it turns the handle over to you. At that point, it's all yours. In order to release the file lock on your file handle, call <b>unlock_open_handle()</b> on it. Otherwise the lock will remain for the life of your process. If you don't want to use the free portable file locking, remember the &quot;no_lock&quot; option, which will turn off file locking for your open handle. Seldom, however, should you ever opt to not use file locking unless you really know what you are doing. The only obvious exception would be if you are working with files on a network-mounted filesystem like NFS or SMB (CIFS), in which case locking can be buggy.</p> <p>If the file does not yet exist it will be created, and it will be created with a bitmask of [bitmask] if you specify a file creation bitmask using the 'bitmask' option, otherwise the file will be created with the default bitmask of oct 777. The bitmask is combined with the current user's umask, whether you specify a value or not. This is a function of Perl, not File::Util.</p> <p>If specified, the bitmask must be supplied in the form of an octal number as required by the native perl umask function. <i>See &quot;umask&quot; in perlfunc</i> for more information about the format of the bitmask argument. If the file [file name] already exists then the bitmask argument has no effect and is silently ignored.</p> <p>Any non-existent directories in the path preceding the actual file name will be automatically (and silently - no warnings) created for you and any new directories will be created with a bitmask of [dbitmask], provided you specify a directory creation bitmask with the 'dbitmask' option.</p> <p>If specified, the directory creation bitmask [dbitmask] must be supplied in the form required by the native perl umask function.</p> <p>If there is an error while trying to create any preceding directories, the failure results in a fatal error with an error. If all directories preceding the name of the file already exist, the dbitmask argument has no effect and is silently ignored.</p> </dd> 
<dt><b>Native Perl open modes</b></dt> 
<dd>The default behavior of &quot;open_handle()&quot; is to open file handles using Perl's native &quot;open()&quot; <i>(see &quot;open&quot; in perlfunc)</i>. Unless you use the &quot;use_sysopen&quot; option, only then are the following modes valid:</dd>
</dl> <dl> 
<dt>&quot;mode =&gt; 'read'&quot; (this is the default mode)</dt> 
<dd>[file name] is opened in read-only mode. If the file does not yet exist then a fatal error will occur.</dd> 
<dt>&quot;mode =&gt; 'write'&quot;</dt> 
<dd>[file name] is created if it does not yet exist. If [file name] already exists then its contents are overwritten with the new content provided.</dd> 
<dt>&quot;mode =&gt; 'append'&quot;</dt> 
<dd>[file name] is created if it does not yet exist. If [file name] already exists its contents will be preserved and the new content you provide will be appended to the end of the file.</dd>
</dl> 
<dl> 
<dt><b>System level open modes (&quot;open a la C&quot;)</b></dt> 
<dd>Optionally you can ask &quot;File::Util&quot; to open your handle using &quot;CORE::sysopen&quot; instead of using the native Perl &quot;CORE::open()&quot;. This is accomplished by enabling the &quot;use_sysopen&quot; option. Using this feature opens up more possibilities as far as the open modes you can choose from, but also carries with it a few caveats so you have to be careful, just as you'd have to be a little more careful when using &quot;sysopen()&quot; anyway. <p>Specifically you need to remember that when using this feature you must NOT mix different types of I/O when working with the file handle. You can't go opening file handles with &quot;sysopen()&quot; and print to them as you normally would print to a file handle. You have to use &quot;syswrite()&quot; instead. The same applies here. If you get a &quot;sysopen()&quot;'d filehandle from &quot;open_handle()&quot; it is imperative that you use &quot;syswrite()&quot; on it. You'll also need to use &quot;sysseek()&quot; and other type of &quot;sys&quot;* commands on the filehandle instead of their native Perl equivalents.</p> <p>(see &quot;sysopen&quot; in perlfunc, &quot;syswrite&quot; in perlfunc, &quot;sysseek&quot; in perlfunc, &quot;sysread&quot; in perlfunc)</p> <p>That said, here are the different modes you can choose from to get a file handle when using the &quot;use_sysopen&quot; option. Remember that these won't work unless you use that option, and will generate an error if you try using them without it. The standard 'read', 'write', and 'append' modes are already available to you by default. These are the extended modes:</p> </dd>
</dl> <dl> 
<dt>&quot;mode =&gt; 'rwcreate'&quot;</dt> 
<dd>[file name] is opened in read-write mode, and will be created for you if it does not already exist.</dd> 
<dt>&quot;mode =&gt; 'rwupdate'&quot;</dt> 
<dd>[file name] is opened for you in read-write mode, but must already exist. If it does not exist, a fatal error will result.</dd> 
<dt>&quot;mode =&gt; 'rwclobber'&quot;</dt> 
<dd>[file name] is opened for you in read-write mode. If the file already exists it's contents will be &quot;clobbered&quot; or wiped out. The file will then be empty and you will be working with the then-truncated file. This can not be undone. Once you call &quot;open_handle()&quot; using this option, your file WILL be wiped out. If the file does not exist yet, it will be created for you.</dd> 
<dt>&quot;mode =&gt; 'rwappend'&quot;</dt> 
<dd>[file name] will be opened for you in read-write mode ready for appending. The file's contents will not be wiped out; they will be preserved and you will be working in append fashion. If the file does not exist, it will be created for you.</dd>
</dl> <p>Remember to use &quot;sysread()&quot; and not plain &quot;read()&quot; when reading those &quot;sysopen()&quot;'d filehandles!</p> <dl> 
<dt><b>Options accepted by </b><b>&quot;open_handle()&quot;</b><b></b></dt> 

</dl> <dl> 
<dt>&quot;binmode =&gt; [ boolean or 'utf8' ]&quot;</dt> 
<dd>Tell File::Util to open the file in binmode (if set to a true boolean: <b></b><b>1</b><b></b>), or to open the file with UTF-8 encoding, specify a value of <b></b><b>&quot;utf8&quot;</b><b></b> to this option. <i>(see &quot;binmode&quot; in perlfunc)</i>. <p>You need Perl 5.8 or better to use &quot;utf8&quot; or your program will fail with an error message.</p> <p>Example Usage:</p>  <pre>   $ftl-&gt;open_handle( 'encoded.txt' =&gt; { binmode =&gt; 'utf8' } );
    </pre> </dd> 
<dt>&quot;no_lock =&gt; boolean&quot;</dt> 
<dd>By default this method will attempt to get a lock on the file while it is being read, following whatever rules are in place for the flock policy established either by default (implicitly) or changed by you in a call to <b>File::Util::flock_rules()</b> <i>(see </i><b><i>flock_rules()</i></b><i>)</i>. <p>This method will not try to get a lock on the file if the File::Util object was created with the option &quot;no_lock&quot; or if this method is called with the option &quot;no_lock&quot;.</p> </dd> 
<dt>&quot;use_sysopen =&gt; boolean&quot;</dt> 
<dd>Instead of opening the file using Perl's native &quot;open()&quot; command, &quot;File::Util&quot; will open the file with the &quot;sysopen()&quot; command. You will have to remember that your filehandle is a &quot;sysopen()&quot;'d one, and that you will not be able to use native Perl I/O functions on it. You will have to use the &quot;sys&quot;* equivalents. See perlopentut for a more in-depth explanation of why you can't mix native Perl I/O with system I/O.</dd>
</dl>  <h3>&quot;read_limit&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;read_limit( [positive integer] )&quot;</dt> 
<dd>By default, the largest size file that File::Util will read into memory and return via the load_file is 52428800 bytes (50 megabytes). <p>This value can be modified by calling this method with an integer value reflecting the new limit you want to impose, in bytes. For example, if you want to set the limit to 10 megabytes, call the method with an argument of 10485760.</p> <p>If this method is called without an argument, the read limit currently in force for the File::Util object will be returned.</p> </dd>
</dl> <h3>&quot;return_path&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;return_path( [string] )&quot;</dt> 
<dd>Takes the file path from the file name provided and returns it such that &quot;/who/you/callin/scruffy.txt&quot; is returned as &quot;/who/you/callin&quot;. <p>This method is optimized for speed and returns anything that could possibly be a file path, even if that means the path is actually &quot;foo.bar&quot; if you passed it such an argument. Technically, you could indeed have a directory named &quot;blaster.txt&quot;, so this method doesn't distinguish between strings that look like file names and ones that don't.</p> <p>If you want one that does, you need to use &quot;strict_path()&quot; instead. <i>(see strict_path)</i></p> </dd>
</dl> <h3>&quot;size&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;size( [file name] )&quot;</dt> 
<dd>Returns the file size of [file name] in bytes. Returns 0 if the file is empty. Returns &quot;undef&quot; if the file does not exist.</dd>
</dl> <h3>&quot;split_path&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;split_path( [string] )&quot;</dt> 
<dd>Takes a path/filename, fully-qualified or relative (it doesn't matter), and it returns a list comprising the root of the path (if any), each directory in the path, and the final part of the path (be it a file, a directory, or otherwise) <p>This method doesn't divine or detect any information about the path, it simply manipulates the string value. It doesn't map it to any real filesystem object. It doesn't matter whether or not the file/path named in the input string exists or not.</p> </dd>
</dl> <h3>&quot;strict_path&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;strict_path( [string] )&quot;</dt> 
<dd>Works just like &quot;return_path()&quot; except that it is more strict in what it returns. If you pass it a string that does not &quot;look&quot; like a path (a string with no directory separators or that is not &quot;.&quot; or &quot;..&quot;), then this method will return &quot;undef&quot;. <p>If you'd like to get a default path string returned instead of &quot;undef&quot;, then you want to use the &quot;default_path()&quot; method instead.</p> <p><i>(see also return_path and default_path)</i></p> </dd>
</dl> <h3>&quot;strip_path&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;strip_path( [string] )&quot;</dt> 
<dd>Strips the file path from the file name provided and returns the file name only. <p>Given &quot;/kessel/run/12/parsecs&quot;, it returns &quot;parsecs&quot;</p> <p>Given &quot;C:\you\scoundrel&quot;, it returns &quot;scoundrel&quot;</p> </dd>
</dl> <h3>&quot;touch&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;touch( [file name] )&quot;</dt> 
<dd>Behaves like the *nix &quot;touch&quot; command; Updates the access and modification times of the specified file to the current time. If the file does not exist, &quot;File::Util&quot; tries to create it empty. This method will fail with a fatal error if system permissions deny alterations to or creation of the file. <p>Returns 1 if successful. If unsuccessful, fails with an error.</p> </dd>
</dl> <h3>&quot;trunc&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;trunc( [file name] )&quot;</dt> 
<dd>Truncates [file name] (i.e.- wipes out, or &quot;clobbers&quot; the contents of the specified file.) Returns 1 if successful. If unsuccessful, fails with a descriptive error message about what went wrong.</dd>
</dl> <h3>&quot;unlock_open_handle&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;unlock_open_handle([file handle])&quot;</dt> 
<dd>Release the flock on a file handle you opened with open_handle. <p>Returns true on success, false on failure. Will not raise a fatal error if the unlock operation fails. You can capture the return value from your call to this method and &quot;die()&quot; if you so desire. Failure is not ever very likely, or &quot;File::Util&quot; wouldn't have been able to get a portable lock on the file in the first place.</p> <p>If &quot;File::Util&quot; wasn't able to ever lock the file due to limitations of your operating system, a call to this method will return a true value.</p> <p>If file locking has been disabled on the file handle via the &quot;no_lock&quot; option at the time open_handle was called, or if file locking was disabled using the use_flock method, or if file locking was disabled on the entire &quot;File::Util&quot; object at the time of its creation <i>(see </i><b><i>new()</i></b><i>)</i>, calling this method will have no effect and a true value will be returned.</p> </dd>
</dl> <h3>&quot;use_flock&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;use_flock( [true / false value] )&quot;</dt> 
<dd>When called without any arguments, this method returns a true or false value to reflect the current use of &quot;flock()&quot; within the File::Util object. <p>When called with a true or false value as its single argument, this method will tell the File::Util object whether or not it should attempt to use &quot;flock()&quot; in its I/O operations. A true value indicates that the File::Util object will use &quot;flock()&quot; if available, a false value indicates that it will not. The default is to use &quot;flock()&quot; when available on your system.</p> </dd>
</dl> <dl> 
<dt><i></i><b><i>DON'T USE FLOCK ON NETWORK FILESYSTEMS</i></b><i></i></dt> 
<dd>If you are working with files on an NFS mount, or a Windows file share, it is quite likely that using flock will be buggy and cause unexpected failures in your program. You should not use flock in such situations.</dd> 
<dt><i></i><b><i>A WORD OF CAUTION FOR SOLARIS USERS</i></b><i></i></dt> 
<dd>File locking has known issues on <b>SOLARIS</b>. Solaris claims to offer a native &quot;flock()&quot; implementation, but after obtaining a lock on a file, Solaris will very often just silently refuse to unlock it again until your process has completely exited. This is not an issue with File::Util or even with Perl itself. Other programming languages encounter the same problems; it is a system-level issue. So please be aware of this if you are a Solaris user and want to use file locking on your OS. <p>You may have to explicitly disable file locking completely.</p> </dd>
</dl>  <h3>&quot;write_file&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;write_file( [file name] =&gt; [string] =&gt; { other_options } )&quot;</dt> 
 
<dt><i>OR:</i> &quot;write_file( { file =&gt; [file name], content =&gt; [string], mode =&gt; [mode], other_options } )&quot;</dt> 
<dd>Syntax Examples:  <pre>   # get some content (a string returned from a function call, perhaps)
   my $answer = ask_commissioner( 'Can he be trusted?' );
   $ftl-&gt;write_file( 'Harvey_Dent.txt' =&gt; $answer );
      -OR-
   # get some binary content, maybe a picture...
   my $binary_data = get_mugshot( alias =&gt; 'twoface' );
   $ftl-&gt;write_file( 'suspect.png' =&gt; $binary_data =&gt; { binmode =&gt; 1 } );
      -OR-
   # write a file with UTF-8 encoding (unicode character support)
   $ftl-&gt;write_file( 'encoded.txt' =&gt; $encoded_data =&gt; { binmode =&gt; 'utf8' } );
      -OR-
   $ftl-&gt;write_file(
      {
         file    =&gt; '/gotham/city/ballots/Bruce_Wayne.txt',
         content =&gt; 'Vote for Harvey!',
         bitmask =&gt; oct 600, # &lt;- secret ballot file permissions
      }
   );
    </pre> <p>Attempts to write [string] to [file name] in mode [mode]. If the file does not yet exist it will be created, and it will be created with a bitmask of [bitmask] if you specify a file creation bitmask using the 'bitmask' option, otherwise the file will be created with the default bitmask of oct 777. The bitmask is combined with the current user's umask, whether you specify a value or not. This is a function of Perl, not File::Util.</p> <p>[string] should be a string or a scalar variable containing a string. The string can be any type of data, such as a binary stream, or ascii text with line breaks, etc. Be sure to enable the &quot;binmode =&gt; 1&quot; option for binary streams, and be sure to specify a value of &quot;binmode =&gt; 'utf8'&quot; for UTF-8 encoded data.</p> <p>NOTE: that you will need Perl version 5.8 or better to use the 'utf8' feature, or your program will fail with an error.</p> <p>If specified, the bitmask must be supplied in the form of an octal number, as required by the native perl umask function. <i>see &quot;umask&quot; in perlfunc</i> for more information about the format of the bitmask argument. If the file [file name] already exists then the bitmask argument has no effect and is silently ignored.</p> <p>Returns 1 if successful or fails with an error if not successful.</p> <p>Any non-existent directories in the path preceding the actual file name will be automatically (and silently - no warnings) created for you and new directories will be created with a bitmask of [dbitmask], provided you specify a directory creation bitmask with the 'dbitmask' option.</p> <p>If specified, the directory creation bitmask [dbitmask] must be supplied in the form required by the native perl umask function.</p> <p>If there is a problem while trying to create any preceding directories, the failure results in a fatal error. If all directories preceding the name of the file already exist, the dbitmask argument has no effect and is silently ignored.</p> </dd>
</dl> <dl> 
<dt>&quot;mode =&gt; 'write'&quot; (this is the default mode)</dt> 
<dd>[file name] is created if it does not yet exist. If [file name] already exists then its contents are overwritten with the new content provided.</dd> 
<dt>&quot;mode =&gt; 'append'&quot;</dt> 
<dd>[file name] is created if it does not yet exist. If [file name] already exists its contents will be preserved and the new content you provide will be appended to the end of the file.</dd>
</dl> <dl> 
<dt><b>Options accepted by </b><b>&quot;write_file()&quot;</b><b></b></dt> 

</dl> <dl> 
<dt>&quot;binmode =&gt; [ boolean or 'utf8' ]&quot;</dt> 
<dd>Tell File::Util to write the file in binmode (if set to a true boolean: <b></b><b>1</b><b></b>), or to write the file with UTF-8 encoding, specify a value of <b></b><b>&quot;utf8&quot;</b><b></b> to this option. <i>(see &quot;binmode&quot; in perlfunc)</i>. <p>You need Perl 5.8 or better to use &quot;utf8&quot; or your program will fail with an error message.</p> <p>Example Usage:</p>  <pre>   $ftl-&gt;write_file( 'encoded.txt' =&gt; $encoded_data =&gt; { binmode =&gt; 'utf8' } );
    </pre> </dd> 
<dt>&quot;empty_writes_OK =&gt; boolean&quot;</dt> 
<dd>Allows you to call this method without providing a content argument (it lets you create an empty file without warning you or failing. Be advised that if you enable this option, it will have the same effect as truncating a file that already has content in it (i.e.- it will &quot;clobber&quot; non-empty files)</dd> 
<dt>&quot;no_lock =&gt; boolean&quot;</dt> 
<dd>By default this method will attempt to get a lock on the file while it is being read, following whatever rules are in place for the flock policy established either by default (implicitly) or changed by you in a call to <b>File::Util::flock_rules()</b> <i>(see </i><b><i>flock_rules()</i></b><i>)</i>. <p>This method will not try to get a lock on the file if the File::Util object was created with the option &quot;no_lock&quot; or if this method is called with the option &quot;no_lock&quot; enabled.</p> </dd>
</dl>   <h3>&quot;valid_filename&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;valid_filename( [string] )&quot;</dt> 
<dd>For the given string, returns 1 if the string is a legal file name for the system on which the program is running, or returns undef if it is not. This method does not test for the validity of file paths! It tests for the validity of file names only. (It is used internally to check beforehand if a file name is usable when creating new files, but is also a public method available for external use.)</dd>
</dl> <h2>CONSTANTS</h2> <h3>&quot;NL&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;NL&quot;</dt> 
<dd>Short for &quot;<b>N</b>ew <b>L</b>ine&quot;. Returns the correct new line character (or character sequence) for the system on which your program runs.</dd>
</dl> <h3>&quot;SL&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;SL&quot;</dt> 
<dd>Short for &quot;<b>Sl</b>ash&quot;. Returns the correct directory path separator for the system on which your program runs.</dd>
</dl> <h3>&quot;OS&quot;</h3>
<dl> 
<dt><i>Syntax:</i> &quot;OS&quot;</dt> 
<dd>Returns the File::Util keyword for the operating system <b>FAMILY</b> it detected. The keyword for the detected operating system will be one of the following, derived from the contents of $^O, or if $^O can not be found, from the contents of $Config::Config{osname} (see native Config library), or if that doesn't contain a recognizable value, finally falls back to &quot;UNIX&quot;. <p>Generally speaking, Linux operating systems are going to be detected as &quot;UNIX&quot;. This isn't a bug. The OS FAMILY to which it belongs uses &quot;UNIX&quot; style filesystem conventions and line endings, which are the relevant things to file handling operations.</p> </dd>
</dl> <dl> 
<dt>UNIX</dt> 
<dd>Specifics: OS name =~ /^(?:darwin|bsdos)/i</dd> 
<dt>CYGWIN</dt> 
<dd>Specifics: OS name =~ /^cygwin/i</dd> 
<dt>WINDOWS</dt> 
<dd>Specifics: OS name =~ /^MSWin/i</dd> 
<dt>VMS</dt> 
<dd>Specifics: OS name =~ /^vms/i</dd> 
<dt>DOS</dt> 
<dd>Specifics: OS name =~ /^dos/i</dd> 
<dt>MACINTOSH</dt> 
<dd>Specifics: OS name =~ /^MacOS/i</dd> 
<dt>EPOC</dt> 
<dd>Specifics: OS name =~ /^epoc/i</dd> 
<dt>OS2</dt> 
<dd>Specifics: OS name =~ /^os2/i</dd>
</dl>  <h2>AUTHORS</h2>
<p>Tommy Butler &lt;http://www.atrixnet.com/contact&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright(C) 2001-2013, Tommy Butler. All rights reserved.</p> <h2>LICENSE</h2>
<p>This library is free software, you may redistribute it and/or modify it under the same terms as Perl itself. For more details, see the full text of the LICENSE file that is included in this distribution.</p> <h2>LIMITATION OF WARRANTY</h2>
<p>This software is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>SEE ALSO</h2>
<p>File::Util::Cookbook, File::Util::Manual::Examples, File::Util</p>
