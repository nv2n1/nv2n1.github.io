---

title: "ruby(1)"
name: "ruby"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ruby/"
description: "ruby – Interpreted object-oriented scripting language"
---

<p><code>ruby</code> – Interpreted object-oriented scripting language</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ruby</code></td> <td>[<code>--copyright</code>] [<code>--version</code>] [<code>-SUacdlnpswvy</code>] [<code>-0</code>[<var>octal</var>]] [<code>-C</code> <var>directory</var>] [<code>-E</code> <var>external</var>[:<var>internal</var>]] [<code>-F</code>[<var>pattern</var>]] [<code>-I</code> <var>directory</var>] [<code>-K</code>[<var>c</var>]] [<code>-T</code>[<var>level</var>]] [<code>-W</code>[<var>level</var>]] [<code>-e</code> <var>command</var>] [<code>-i</code>[<var>extension</var>]] [<code>-r</code> <var>library</var>] [<code>-x</code>[<var>directory</var>]] [<code>--</code>{<code>enable</code>|<code>disable</code>}-<var>FEATURE</var>] [<code>--dump</code>=<var>target</var>] [<code>--verbose</code>] [<code>--crash-report</code>=<var>template</var>] [<code>--</code>] [<var>program_file</var>] [<var>argument ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Ruby is an interpreted scripting language for quick and easy object-oriented programming. It has many features to process text files and to do system management tasks (like in Perl). It is simple, straight-forward, and extensible.</p>
<p>If you want a language for easy object-oriented programming, or you don't like the Perl ugliness, or you do like the concept of LISP, but don't like too many parentheses, Ruby might be your language of choice.</p> <h2>FEATURES</h2>
<p>Ruby's features are as follows:</p>
<dl> 
<dt><b>Interpretive</b></dt> 
<dd>Ruby is an interpreted language, so you don't have to recompile programs written in Ruby to execute them.</dd> 
<dt><b>Variables have no type (dynamic typing)</b></dt> 
<dd>Variables in Ruby can contain data of any type. You don't have to worry about variable typing. Consequently, it has a weaker compile time check.</dd> 
<dt><b>No declaration needed</b></dt> 
<dd>You can use variables in your Ruby programs without any declarations. Variable names denote their scope - global, class, instance, or local.</dd> 
<dt><b>Simple syntax</b></dt> 
<dd>Ruby has a simple syntax influenced slightly from Eiffel.</dd> 
<dt><b>No user-level memory management</b></dt> 
<dd>Ruby has automatic memory management. Objects no longer referenced from anywhere are automatically collected by the garbage collector built into the interpreter.</dd> 
<dt><b>Everything is an object</b></dt> 
<dd>Ruby is a purely object-oriented language, and was so since its creation. Even such basic data as integers are seen as objects.</dd> 
<dt><b>Class, inheritance, and methods</b></dt> 
<dd>Being an object-oriented language, Ruby naturally has basic features like classes, inheritance, and methods.</dd> 
<dt><b>Singleton methods</b></dt> 
<dd>Ruby has the ability to define methods for certain objects. For example, you can define a press-button action for certain widget by defining a singleton method for the button. Or, you can make up your own prototype based object system using singleton methods, if you want to.</dd> 
<dt><b>Mix-in by modules</b></dt> 
<dd>Ruby intentionally does not have the multiple inheritance as it is a source of confusion. Instead, Ruby has the ability to share implementations across the inheritance tree. This is often called a ‘Mix-in’.</dd> 
<dt><b>Iterators</b></dt> 
<dd>Ruby has iterators for loop abstraction.</dd> 
<dt><b>Closures</b></dt> 
<dd>In Ruby, you can objectify the procedure.</dd> 
<dt><b>Text processing and regular expressions</b></dt> 
<dd>Ruby has a bunch of text processing features like in Perl.</dd> 
<dt><b>M17N, character set independent</b></dt> 
<dd>Ruby supports multilingualized programming. Easy to process texts written in many different natural languages and encoded in many different character encodings, without dependence on Unicode.</dd> 
<dt><b>Bignums</b></dt> 
<dd>With built-in bignums, you can for example calculate factorial(400).</dd> 
<dt><b>Reflection and domain specific languages</b></dt> 
<dd>Class is also an instance of the Class class. Definition of classes and methods is an expression just as 1+1 is. So your programs can even write and modify programs. Thus you can write your application in your own programming language on top of Ruby.</dd> 
<dt><b>Exception handling</b></dt> 
<dd>As in Java(tm).</dd> 
<dt><b>Direct access to the OS</b></dt> 
<dd>Ruby can use most UNIX system calls, often used in system programming.</dd> 
<dt><b>Dynamic loading</b></dt> 
<dd>On most UNIX systems, you can load object files into the Ruby interpreter on-the-fly.</dd> 
<dt><b>Rich libraries</b></dt> 
<dd>In addition to the “builtin libraries” and “standard libraries” that are bundled with Ruby, a vast amount of third-party libraries (“gems”) are available via the package management system called ‘RubyGems’, namely the <a href="/docs/linux/man/1-gem/">gem</a>(1) command. Visit RubyGems.org (<a href="https://rubygems.org/">https://rubygems.org/</a>) to find the gems you need, and explore GitHub (<a href="https://github.com/">https://github.com/</a>) to see how they are being developed and used.</dd>
</dl> <h2>OPTIONS</h2>
<p>The Ruby interpreter accepts the following command-line options (switches). They are quite similar to those of <a href="/docs/linux/man/1-perl/">perl</a>(1).</p>

<dl> 
<dt><code>--copyright</code></dt> 
<dd>Prints the copyright notice, and quits immediately without running any script.  </dd> 
<dt><code>--version</code></dt> 
<dd>Prints the version of the Ruby interpreter, and quits immediately without running any script.  </dd> 
<dt><code>-0</code>[<var>octal</var>]</dt> 
<dd>(The digit “zero”.) Specifies the input record separator (<code>$/</code>) as an octal number. If no digit is given, the null character is taken as the separator. Other switches may follow the digits. <code>-00</code> turns Ruby into paragraph mode. <code>-0777</code> makes Ruby read whole file at once as a single string since there is no legal character with that value.  </dd> 
<dt><code>-C</code> <var>directory</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-X</code> <var>directory</var></dt> 
<dd>Causes Ruby to switch to the directory.  </dd> 
<dt><code>-E</code> <var>external</var>[:<var>internal</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>--encoding</code> <var>external</var>[:<var>internal</var>]</dt> 
<dd>Specifies the default value(s) for external encodings and internal encoding. Values should be separated with colon (:). <p>You can omit the one for internal encodings, then the value (<code>Encoding.default_internal</code>) <code>will be nil.</code></p>  </dd> 
<dt><code>--external-encoding</code>=<var>encoding</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--internal-encoding</code>=<var>encoding</var></dt> 
<dd>Specify the default external or internal character encoding  </dd> 
<dt><code>-F</code> <var>pattern</var></dt> 
<dd>Specifies input field separator (<code>$;</code>).  </dd> 
<dt><code>-I</code> <var>directory</var></dt> 
<dd>Used to tell Ruby where to load the library scripts. Directory path will be added to the load-path variable (<code>$:</code>).  </dd> 
<dt><code>-K</code> <var>kcode</var></dt> 
<dd>Specifies KANJI (Japanese) encoding. The default value for script encodings (<code>__ENCODING__</code>) <code>and external encodings</code> (<code>Encoding.default_external</code>) <code>will be the specified one.</code> <var>kcode</var> can be one of <dl> 
<dt><b>e</b></dt> 
<dd>EUC-JP</dd> 
<dt><b>s</b></dt> 
<dd>Windows-31J (CP932)</dd> 
<dt><b>u</b></dt> 
<dd>UTF-8</dd> 
<dt><b>n</b></dt> 
<dd>ASCII-8BIT (BINARY)</dd> </dl>  </dd> 
<dt><code>-S</code></dt> 
<dd>Makes Ruby use the <code>PATH</code> environment variable to search for script, unless its name begins with a slash. This is used to emulate <code>#!</code> on machines that don't support it, in the following manner: <pre>#! /usr/local/bin/ruby
# This line makes the next one a comment in Ruby \
  exec /usr/local/bin/ruby -S $0 $*</pre> <p>On some systems <code>$0</code> does not always contain the full pathname, so you need the <code>-S</code> switch to tell Ruby to search for the script if necessary (to handle embedded spaces and such). A better construct than <code>$*</code> would be <code>${1+&quot;$@&quot;}</code>, but it does not work if the script is being interpreted by <a href="/docs/linux/man/1-csh/">csh</a>(1).</p>  </dd> 
<dt><code>-T</code>[<var>level=1</var>]</dt> 
<dd>Turns on taint checks at the specified level (default 1).  </dd> 
<dt><code>-U</code></dt> 
<dd>Sets the default value for internal encodings (<code>Encoding.default_internal</code>) <code>to UTF-8.</code>  </dd> 
<dt><code>-W</code>[<var>level=2</var>]</dt> 
<dd>Turns on verbose mode at the specified level without printing the version message at the beginning. The level can be; <dl> 
<dt><b>0</b></dt> 
<dd>Verbose mode is &quot;silence&quot;. It sets the <code>$VERBOSE</code> to nil.</dd> 
<dt><b>1</b></dt> 
<dd>Verbose mode is &quot;medium&quot;. It sets the <code>$VERBOSE</code> to false.</dd> 
<dt><b>2 (default)</b></dt> 
<dd>Verbose mode is &quot;verbose&quot;. It sets the <code>$VERBOSE</code> to true. <code>-W</code>2 is the same as <code>-w</code></dd> </dl>  </dd> 
<dt><code>-a</code></dt> 
<dd>Turns on auto-split mode when used with <code>-n</code> or <code>-p</code>. In auto-split mode, Ruby executes <p><code>$F = $_.split</code></p> at beginning of each loop.  </dd> 
<dt><code>--backtrace-limit</code>=<var>num</var></dt> 
<dd>Limits the maximum length of backtraces to <var>num</var> lines (default -1, meaning no limit).  </dd> 
<dt><code>-c</code></dt> 
<dd>Causes Ruby to check the syntax of the script and exit without executing. If there are no syntax errors, Ruby will print “Syntax OK” to the standard output.  </dd> 
<dt><code>-d</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--debug</code></dt> 
<dd>Turns on debug mode. <code>$DEBUG</code> will be set to true.  </dd> 
<dt><code>-e</code> <var>command</var></dt> 
<dd>Specifies script from command-line while telling Ruby not to search the rest of the arguments for a script file name.  </dd> 
<dt><code>-h</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--help</code></dt> 
<dd>Prints a summary of the options.  </dd> 
<dt><code>-i</code> <var>extension</var></dt> 
<dd>Specifies in-place-edit mode. The extension, if specified, is added to old file name to make a backup copy. For example: <pre>% echo matz &gt; /tmp/junk
% cat /tmp/junk
matz
% ruby -p -i.bak -e '$_.upcase!' /tmp/junk
% cat /tmp/junk
MATZ
% cat /tmp/junk.bak
matz</pre>  </dd> 
<dt><code>-l</code></dt> 
<dd>(The lowercase letter “ell”.) Enables automatic line-ending processing, which means to firstly set <code>$\</code> to the value of <code>$/</code>, and secondly chops every line read using <code>chomp!</code>.  </dd> 
<dt><code>-n</code></dt> 
<dd>Causes Ruby to assume the following loop around your script, which makes it iterate over file name arguments somewhat like <code>sed</code> <code>-n</code> or <code>awk</code>. <pre>while gets
  ...
end</pre>  </dd> 
<dt><code>-p</code></dt> 
<dd>Acts mostly same as -n switch, but print the value of variable <code>$_</code> at the each end of the loop. For example: <pre>% echo matz | ruby -p -e '$_.tr! &quot;a-z&quot;, &quot;A-Z&quot;'
MATZ</pre>  </dd> 
<dt><code>-r</code> <var>library</var></dt> 
<dd>Causes Ruby to load the library using require. It is useful when using <code>-n</code> or <code>-p</code>.  </dd> 
<dt><code>-s</code></dt> 
<dd>Enables some switch parsing for switches after script name but before any file name arguments (or before a <code>--</code>). Any switches found there are removed from <code>ARGV</code> and set the corresponding variable in the script. For example: <pre>#! /usr/local/bin/ruby -s
# prints &quot;true&quot; if invoked with `-xyz' switch.
print &quot;true\n&quot; if $xyz</pre>  </dd> 
<dt><code>-v</code></dt> 
<dd>Enables verbose mode. Ruby will print its version at the beginning and set the variable <code>$VERBOSE</code> to true. Some methods print extra messages if this variable is true. If this switch is given, and no other switches are present, Ruby quits after printing its version.  </dd> 
<dt><code>-w</code></dt> 
<dd>Enables verbose mode without printing version message at the beginning. It sets the <code>$VERBOSE</code> variable to true.  </dd> 
<dt><code>-x</code>[<var>directory</var>]</dt> 
<dd>Tells Ruby that the script is embedded in a message. Leading garbage will be discarded until the first line that starts with “#!” and contains the string, “ruby”. Any meaningful switches on that line will be applied. The end of the script must be specified with either <code>EOF</code>, <code>^D</code> (<code>control-D</code>), <code>^Z</code> (<code>control-Z</code>), or the reserved word <code>__END__</code>. If the directory name is specified, Ruby will switch to that directory before executing script.  </dd> 
<dt><code>-y</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--yydebug</code></dt> 
<dd>This option is not guaranteed to be compatible. <p>Turns on compiler debug mode. Ruby will print a bunch of internal state messages during compilation. Only specify this switch you are going to debug the Ruby interpreter.</p>  </dd> 
<dt><code>--disable-</code><var>FEATURE</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--enable-</code><var>FEATURE</var></dt> 
<dd>Disables (or enables) the specified <var>FEATURE</var>. <dl> 
<dt><code>--disable-gems</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--enable-gems</code></dt> 
<dd>Disables (or enables) RubyGems libraries. By default, Ruby will load the latest version of each installed gem. The <code>Gem</code> constant is true if RubyGems is enabled, false if otherwise.  </dd> 
<dt><code>--disable-rubyopt</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--enable-rubyopt</code></dt> 
<dd>Ignores (or considers) the <code>RUBYOPT</code> environment variable. By default, Ruby considers the variable.  </dd> 
<dt><code>--disable-all</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--enable-all</code></dt> 
<dd>Disables (or enables) all features.</dd> </dl>  </dd> 
<dt><code>--dump</code>=<var>target</var></dt> 
<dd>Dump some information. <p>Prints the specified target. <var>target</var> can be one of:</p> <dl> 
<dt><b>version</b></dt> 
<dd>Print version description (same as <code>--version).</code></dd> 
<dt><b>usage</b></dt> 
<dd>Print a brief usage message (same as <code>-h).</code></dd> 
<dt><b>help</b></dt> 
<dd>Show long help message (same as <code>--help).</code></dd> 
<dt><b>syntax</b></dt> 
<dd>Check syntax (same as <code>-c</code> <code>--yydebug).</code></dd> </dl> <p>Or one of the following, which are intended for debugging the interpreter:</p> <dl> 
<dt><b>yydebug</b></dt> 
<dd>Enable compiler debug mode (same as <code>--yydebug).</code></dd> 
<dt><b>parsetree</b></dt> 
<dd>Print a textual representation of the Ruby AST for the program.</dd> 
<dt><b>parsetree_with_comment</b></dt> 
<dd>Print a textual representation of the Ruby AST for the program, but with each node annoted with the associated Ruby source code.</dd> 
<dt><b>insns</b></dt> 
<dd>Print a list of disassembled bytecode instructions.</dd> 
<dt><b>insns_without_opt</b></dt> 
<dd>Print the list of disassembled bytecode instructions before various optimizations have been applied.</dd> </dl>  </dd> 
<dt><code>--verbose</code></dt> 
<dd>Enables verbose mode without printing version message at the beginning. It sets the <code>$VERBOSE</code> variable to true. If this switch is given, and no script arguments (script file or <code>-e</code> options) are present, Ruby quits immediately.  </dd> 
<dt><code>--crash-report</code>=<var>template</var></dt> 
<dd>Sets the template of path name to save crash report. See <code>RUBY_CRASH_REPORT</code> environment variable for details.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>RUBYLIB</code></dt> 
<dd>A colon-separated list of directories that are added to Ruby's library load path (<code>$:</code>). <code>Directories from this environment variable are searched</code> before the standard load path is searched. <p>e.g.:</p> <p><code>RUBYLIB=&quot;$HOME/lib/ruby:$HOME/lib/rubyext&quot;</code></p>  </dd> 
<dt><code>RUBYOPT</code></dt> 
<dd>Additional Ruby options. <p>e.g.</p> <p><code>RUBYOPT=&quot;-w -Ke&quot;</code></p> <p>Note that RUBYOPT can contain only <code>-d</code>, <code>-E</code>, <code>-I</code>, <code>-K</code>, <code>-r</code>, <code>-T</code>, <code>-U</code>, <code>-v</code>, <code>-w</code>, <code>-W,</code> <code>--debug</code>, <code>--disable-</code><var>FEATURE</var> and <code>--enable-</code><var>FEATURE</var>.</p>  </dd> 
<dt><code>RUBYPATH</code></dt> 
<dd>A colon-separated list of directories that Ruby searches for Ruby programs when the <code>-S</code> flag is specified. This variable precedes the <code>PATH</code> environment variable.  </dd> 
<dt><code>RUBYSHELL</code></dt> 
<dd>The path to the system shell command. This environment variable is enabled for only mswin32, mingw32, and OS/2 platforms. If this variable is not defined, Ruby refers to <code>COMSPEC</code>.  </dd> 
<dt><code>PATH</code></dt> 
<dd>Ruby refers to the <code>PATH</code> environment variable on calling Kernel#system.</dd>
</dl>
<p>And Ruby depends on some RubyGems related environment variables unless RubyGems is disabled. See the help of <a href="/docs/linux/man/1-gem/">gem</a>(1) as below.</p> <pre>% gem help</pre> <h2>GC ENVIRONMENT</h2>
<p>The Ruby garbage collector (GC) tracks objects in fixed-sized slots, but each object may have auxiliary memory allocations handled by the malloc family of C standard library calls ( <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-calloc/">calloc</a>(3), and <a href="/docs/linux/man/3-realloc/">realloc</a>(3)). In this documentatation, the &quot;heap&quot; refers to the Ruby object heap of fixed-sized slots, while &quot;malloc&quot; refers to auxiliary allocations commonly referred to as the &quot;process heap&quot;. Thus there are at least two possible ways to trigger GC:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Reaching the object limit.</dd> 
<dt><b>2</b></dt> 
<dd>Reaching the malloc limit.</dd>
</dl>
<p>In Ruby 2.1, the generational GC was introduced and the limits are divided into young and old generations, providing two additional ways to trigger a GC:</p>
<dl> 
<dt><b>3</b></dt> 
<dd>Reaching the old object limit.</dd> 
<dt><b>4</b></dt> 
<dd>Reaching the old malloc limit.</dd>
</dl>
<p>There are currently 4 possible areas where the GC may be tuned by the following 11 environment variables:</p>
<dl> 
<dt><code>RUBY_GC_HEAP_INIT_SLOTS</code></dt> 
<dd>Initial allocation slots. Applies to all slot sizes. Introduced in Ruby 2.1, default: 10000.  </dd> 
<dt><code>RUBY_GC_HEAP_%d_INIT_SLOTS</code></dt> 
<dd>Initial allocation of slots in a specific heap. The available heaps can be found in the keys of `GC.stat_heap`. Introduced in Ruby 3.3.  </dd> 
<dt><code>RUBY_GC_HEAP_FREE_SLOTS</code></dt> 
<dd>Prepare at least this amount of slots after GC. Allocate this number slots if there are not enough slots. Introduced in Ruby 2.1, default: 4096  </dd> 
<dt><code>RUBY_GC_HEAP_GROWTH_FACTOR</code></dt> 
<dd>Increase allocation rate of heap slots by this factor. Introduced in Ruby 2.1, default: 1.8, minimum: 1.0 (no growth)  </dd> 
<dt><code>RUBY_GC_HEAP_GROWTH_MAX_SLOTS</code></dt> 
<dd>Allocation rate is limited to this number of slots, preventing excessive allocation due to RUBY_GC_HEAP_GROWTH_FACTOR. Introduced in Ruby 2.1, default: 0 (no limit)  </dd> 
<dt><code>RUBY_GC_HEAP_OLDOBJECT_LIMIT_FACTOR</code></dt> 
<dd>Perform a full GC when the number of old objects is more than R * N, where R is this factor and N is the number of old objects after the last full GC. Introduced in Ruby 2.1.1, default: 2.0  </dd> 
<dt><code>RUBY_GC_MALLOC_LIMIT</code></dt> 
<dd>The initial limit of young generation allocation from the malloc-family. GC will start when this limit is reached. Default: 16MB  </dd> 
<dt><code>RUBY_GC_MALLOC_LIMIT_MAX</code></dt> 
<dd>The maximum limit of young generation allocation from malloc before GC starts. Prevents excessive malloc growth due to RUBY_GC_MALLOC_LIMIT_GROWTH_FACTOR. Introduced in Ruby 2.1, default: 32MB.  </dd> 
<dt><code>RUBY_GC_MALLOC_LIMIT_GROWTH_FACTOR</code></dt> 
<dd>Increases the limit of young generation malloc calls, reducing GC frequency but increasing malloc growth until RUBY_GC_MALLOC_LIMIT_MAX is reached. Introduced in Ruby 2.1, default: 1.4, minimum: 1.0 (no growth)  </dd> 
<dt><code>RUBY_GC_OLDMALLOC_LIMIT</code></dt> 
<dd>The initial limit of old generation allocation from malloc, a full GC will start when this limit is reached. Introduced in Ruby 2.1, default: 16MB  </dd> 
<dt><code>RUBY_GC_OLDMALLOC_LIMIT_MAX</code></dt> 
<dd>The maximum limit of old generation allocation from malloc before a full GC starts. Prevents excessive malloc growth due to RUBY_GC_OLDMALLOC_LIMIT_GROWTH_FACTOR. Introduced in Ruby 2.1, default: 128MB  </dd> 
<dt><code>RUBY_GC_OLDMALLOC_LIMIT_GROWTH_FACTOR</code></dt> 
<dd>Increases the limit of old generation malloc allocation, reducing full GC frequency but increasing malloc growth until RUBY_GC_OLDMALLOC_LIMIT_MAX is reached. Introduced in Ruby 2.1, default: 1.2, minimum: 1.0 (no growth)</dd>
</dl> <h2>STACK SIZE ENVIRONMENT</h2>
<p>Stack size environment variables are implementation-dependent and subject to change with different versions of Ruby. The VM stack is used for pure-Ruby code and managed by the virtual machine. Machine stack is used by the operating system and its usage is dependent on C extensions as well as C compiler options. Using lower values for these may allow applications to keep more Fibers or Threads running; but increases the chance of SystemStackError exceptions and segmentation faults (SIGSEGV). These environment variables are available since Ruby 2.0.0. All values are specified in bytes.</p>

<dl> 
<dt><code>RUBY_THREAD_VM_STACK_SIZE</code></dt> 
<dd>VM stack size used at thread creation. default: 524288 (32-bit CPU) or 1048575 (64-bit)  </dd> 
<dt><code>RUBY_THREAD_MACHINE_STACK_SIZE</code></dt> 
<dd>Machine stack size used at thread creation. default: 524288 or 1048575  </dd> 
<dt><code>RUBY_FIBER_VM_STACK_SIZE</code></dt> 
<dd>VM stack size used at fiber creation. default: 65536 or 131072  </dd> 
<dt><code>RUBY_FIBER_MACHINE_STACK_SIZE</code></dt> 
<dd>Machine stack size used at fiber creation. default: 262144 or 524288</dd>
</dl> <h2>CRASH REPORT ENVIRONMENT</h2>
<dl> 
<dt><code>RUBY_CRASH_REPORT</code></dt> 
<dd>The template of path name to save crash report. default: none</dd>
</dl> <h3>Naming crash report files</h3>
<p>The template can contain <code><b>%</b></code> specifiers which are substituted by the following values when a crash report file is created:</p>

<dl> 
<dt><code><b>%%</b></code></dt> 
<dd>A single <code><b>%</b></code> character.</dd> 
<dt><code><b>%e</b></code></dt> 
<dd>Basename of executable.</dd> 
<dt><code><b>%E</b></code></dt> 
<dd>Pathname of executable, with slashes (<b>/</b>) replaced by exclamation marks (<b>!</b>).</dd> 
<dt><code><b>%f</b></code></dt> 
<dd>Basename of the program name, <code>$0</code>.</dd> 
<dt><code><b>%F</b></code></dt> 
<dd>Pathname of the program name, <code>$0</code>, with slashes (<b>/</b>) replaced by exclamation marks (<b>!</b>).</dd> 
<dt><code><b>%p</b></code></dt> 
<dd>PID of dumped process.</dd> 
<dt><code><b>%t</b></code></dt> 
<dd>Time of dump, expressed as seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).</dd> 
<dt><code><b>%NNN</b></code></dt> 
<dd>A character code in octal.</dd>
</dl>
<p>A single <code><b>%</b></code> at the end of the template is dropped from the core filename, as is the combination of a <code><b>%</b></code> followed by any character other than those listed above. All other characters in the template become a literal part of the core filename. The template may include '/' characters, which are interpreted as delimiters for directory names.</p> <h3>Piping crash reports to a program</h3>
<p>If the first character of this file is a pipe symbol (<b>|</b>), then the remainder of the line is interpreted as the command-line for a program (or script) that is to be executed.</p>
<p>The pipe template is split on spaces into an argument list before the template parameters are expanded.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><a href="https://www.ruby-lang.org/">https://www.ruby-lang.org/</a></dt> 
<dd>The official web site.</dd> 
<dt><a href="https://www.ruby-toolbox.com/">https://www.ruby-toolbox.com/</a></dt> 
<dd>Comprehensive catalog of Ruby libraries.</dd>
</dl> <h2>REPORTING BUGS</h2>
<ul> <li>Security vulnerabilities should be reported via an email to <a href="mailto:security@ruby-lang.org">security@ruby-lang.org</a>. Reported problems will be published after being fixed.</li> <li>Other bugs and feature requests can be reported via the Ruby Issue Tracking System (<a href="https://bugs.ruby-lang.org/">https://bugs.ruby-lang.org/</a>). Do not report security vulnerabilities via this system because it publishes the vulnerabilities immediately.</li>
</ul> <h2>AUTHORS</h2>
<p>Ruby is designed and implemented by Yukihiro Matsumoto ⟨matz@netlab.jp⟩.</p>
<p>See ⟨<a href="https://github.com/ruby/ruby/graphs/contributors">https://github.com/ruby/ruby/graphs/contributors</a>⟩ for contributors to Ruby.</p>
