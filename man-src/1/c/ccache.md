---

title: "ccache(1)"
name: "ccache"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccache/"
description: "ccache – a fast C/C++ compiler cache"
---

<p>ccache – a fast C/C++ compiler cache</p> <h2>SYNOPSIS</h2>
<pre><code>ccache [ccache options]
ccache [KEY=VALUE ...] compiler [compiler options]
compiler [compiler options]</code></pre><p>The first form takes options described in COMMAND LINE OPTIONS below. The second form invokes the compiler, optionally using configuration options as KEY=VALUE arguments. In the third form, ccache is masquerading as the compiler as described in RUN MODES.</p><h2>DESCRIPTION</h2>
<p>Ccache is a compiler cache that speeds up recompilation by storing the results of previous compilations and reusing them when the same compilation is performed again.</p>
<p>Ccache is designed to produce exactly the same compiler output as a normal compilation. The only difference you should notice is faster build times. Any known exceptions to this behavior are documented in the <i>CAVEATS</i> section. If you find a case where ccache produces different output than expected, please report it to us.</p> <h2>RUN MODES</h2>
<p>There are two ways to use ccache to cache compilations:</p>

<p>1.<b>Prefix method</b>: Add ccache before your compilation command. This is the simplest approach when you want to try ccache or use it for specific projects. Example:</p> <pre>ccache gcc -c example.c</pre> 
<p>2.<b>Masquerade method</b>: Make ccache appear as the compiler by creating a symbolic link to ccache with the compiler’s name. This is useful when you want to use ccache for all compilations. To set up ccache to masquerade as gcc and g++:</p> <pre>ln -s /usr/bin/ccache /usr/local/bin/gcc
ln -s /usr/bin/ccache /usr/local/bin/g++</pre> <p>To do this on a Debian system, it’s easiest to just prepend /usr/lib/ccache to your PATH. /usr/lib/ccache contains symlinks for all compilers currently installed as Debian packages.</p>
<p>On systems that don’t support symbolic links, you can copy ccache instead:</p>
 <pre>cp ccache /usr/local/bin/gcc
cp ccache /usr/local/bin/g++</pre> <p>This works as long as the directory containing the symbolic links or ccache copies appears before the real compiler directory (typically /usr/bin) in your PATH.</p>

<p><br/>
<b>Warning</b></p><p>The masquerade method works well but may conflict with other tools that <br/> use the same technique. See <i>USING CCACHE WITH OTHER COMPILER WRAPPERS</i> for more information.</p>
 <h2>COMMAND LINE OPTIONS</h2>
<p>These command line options apply only when you invoke ccache directly as “ccache”. When ccache masquerades as a compiler (as described in the previous section), you should use the normal compiler options and refer to your compiler’s documentation.</p> <h3>Common options</h3>
<p><b>-c</b>, <b>--cleanup</b></p>
<p>Clean up the cache by removing not recently used cached files until the specified file number and cache size limits are not exceeded. This also recalculates the cache file count and size totals. Normally, there is no need to initiate cleanup manually as ccache keeps the cache below the specified limits at runtime and keeps statistics up to date on each compilation. Forcing a cleanup is mostly useful if you have modified the cache contents manually or believe that the cache size statistics may be inaccurate.</p>
<p><b>-C</b>, <b>--clear</b></p>
<p>Clear the entire cache, removing all cached files, but keeping the configuration file.</p>
<p><b>--config-path</b> <i>PATH</i></p>
<p>Let the command line options operate on configuration file <i>PATH</i> instead of the default. Using this option has the same effect as setting (overriding) the environment variable CCACHE_CONFIGPATH temporarily.</p>
<p><b>-d</b>, <b>--dir</b> <i>PATH</i></p>
<p>Let the command line options operate on cache directory <i>PATH</i> instead of the default. For example, to show statistics for a cache directory at /shared/ccache you can run ccache -d /shared/ccache -s. Using this option has the same effect as setting the environment variable CCACHE_DIR temporarily.</p>
<p><b>--evict-namespace</b> <i>NAMESPACE</i></p>
<p>Remove files created in the given <b>namespace</b> from the cache.</p>
<p><b>--evict-older-than</b> <i>AGE</i></p>
<p>Remove files used less recently than <i>AGE</i> from the cache. <i>AGE</i> should be an unsigned integer with a d (days) or s (seconds) suffix. If combined with --evict-namespace, only remove files within that namespace.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a summary of command line options.</p>
<p><b>-F</b> <i>NUM</i>, <b>--max-files</b> <i>NUM</i></p>
<p>Set the maximum number of files allowed in the cache to <i>NUM</i>. Use 0 for no limit. The value is stored in a configuration file in the cache directory and applies to all future compilations.</p>
<p><b>-M</b> <i>SIZE</i>, <b>--max-size</b> <i>SIZE</i></p>
<p>Set the maximum size of the files stored in the cache. <i>SIZE</i> should be a number followed by an optional suffix: kB, MB, GB, TB (decimal), KiB, MiB, GiB or TiB (binary). The default suffix is GiB. Use 0 for no limit. The value is stored in a configuration file in the cache directory and applies to all future compilations.</p>
<p><b>-X</b> <i>LEVEL</i>, <b>--recompress</b> <i>LEVEL</i></p>
<p>Recompress the cache to level <i>LEVEL</i> using the Zstandard algorithm. The level can be an integer, with the same semantics as the <b>compression_level</b> configuration option, or the special value <b>uncompressed</b> for no compression. See <i>CACHE COMPRESSION</i> for more information. This can potentially take a long time since all files in the cache need to be visited. Only files that are currently compressed with a different level than <i>LEVEL</i> will be recompressed.</p>
<p><b>-o</b> <i>KEY=VALUE</i>, <b>--set-config</b> <i>KEY</i>=<i>VALUE</i></p>
<p>Set configuration option <i>KEY</i> to <i>VALUE</i> in the configuration file. See <i>CONFIGURATION</i> for more information.</p>
<p><b>-x</b>, <b>--show-compression</b></p>
<p>Print cache compression statistics. See <i>CACHE COMPRESSION</i> for more information. This can potentially take a long time since all files in the cache need to be visited.</p>
<p><b>-p</b>, <b>--show-config</b></p>
<p>Print current configuration options and from where they originate (environment variable, configuration file or compile-time default) in human-readable format.</p>
<p><b>--show-log-stats</b></p>
<p>Print statistics counters from the stats log in human-readable format. See <b>stats_log</b>. Use -v/--verbose once or twice for more details.</p>
<p><b>-s</b>, <b>--show-stats</b></p>
<p>Print a summary of configuration and statistics counters in human-readable format. Use -v/--verbose once or twice for more details. See Cache statistics for more information.</p>
<p><b>--stop-storage-helpers</b></p>
<p>Storage helpers normally stop after a period of client inactivity, but this option can be used to stop any running helpers immediately.</p>
<p><b>--threads</b> <i>THREADS</i></p>
<p>Use up to <i>THREADS</i> threads for threaded operations. The default is to use one thread per CPU.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity. The option can be given multiple times.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version and copyright information.</p>
<p><b>-z</b>, <b>--zero-stats</b></p>
<p>Zero the cache statistics (but not the configuration options).</p> <h3>Options for remote file-based storage</h3>
<p><b>--trim-dir</b> <i>PATH</i></p>
<p>Remove not recently used files from directory <i>PATH</i> until it is at most the size specified by --trim-max-size.</p>
<p><br/>
<b>Warning</b></p><p>Don’t use this option to trim the local cache. To trim the local cache <br/> directory to a certain size, use CCACHE_MAXSIZE=<i>SIZE</i> ccache -c<i>.</i></p>
 <p><b>--trim-max-size</b> <i>SIZE</i></p>
<p>Specify the maximum size for --trim-dir. <i>SIZE</i> should be a number followed by an optional suffix: kB, MB, GB, TB (decimal), KiB, MiB, GiB or TiB (binary). The default suffix is GiB. Use 0 for no limit.</p>
<p><b>--trim-method</b> <i>METHOD</i></p>
<p>Specify the method to trim a directory with --trim-dir. Possible values are:</p><p><b>atime</b></p>
<p>LRU (least recently used) using the file access timestamp. This is the default.</p>
<p><b>mtime</b></p>
<p>LRU (least recently used) using the file modification timestamp.</p> <p><b>--trim-recompress</b> <i>LEVEL</i></p>
<p>Recompress to level <i>LEVEL</i> using the Zstandard algorithm when using --trim-dir. The level can be an integer, with the same semantics as the <b>compression_level</b> configuration option, or the special value <b>uncompressed</b> for no compression. See <i>CACHE COMPRESSION</i> for more information. This can potentially take a long time since all files in the cache need to be visited. Only files that are currently compressed with a different level than <i>LEVEL</i> will be recompressed.</p> <h3>Options for scripting or debugging</h3>
<p><b>--checksum-file</b> <i>PATH</i></p>
<p>Print the checksum (128 bit XXH3) of the file at <i>PATH</i> (- for standard input).</p>
<p><b>--extract-result</b> <i>PATH</i></p>
<p>Extract data stored in the result file at <i>PATH</i> (- for standard input). The data will be written to ccache-result.* files in to the current working directory. This option is only useful when debugging ccache and its behavior.</p>
<p><b>--format</b> <i>FORMAT</i></p>
<p>Specify format for --print-log-stats and --print-stats. Possible values are:</p><p><b>tab</b></p>
<p>Tab separated. This is the default.</p>
<p><b>json</b></p>
<p>JSON formatted.</p> <p><b>-k</b> <i>KEY</i>, <b>--get-config</b> <i>KEY</i></p>
<p>Print the value of configuration option <i>KEY</i>. See <i>CONFIGURATION</i> for more information.</p>
<p><b>--hash-file</b> <i>PATH</i></p>
<p>Print the hash (160 bit BLAKE3) of the file at <i>PATH</i> (- for standard input). This is only useful when debugging ccache and its behavior.</p>
<p><b>--inspect</b> <i>PATH</i></p>
<p>Print the content of a result or manifest file at <i>PATH</i> (- for standard input) to standard output in human-readable format. File content embedded in a result file will however not be printed; use --extract-result to extract the file content. This option is only useful when debugging ccache and its behavior.</p>
<p><b>--print-log-stats</b></p>
<p>Print statistics counters from the stats log in machine-parsable (tab-separated or JSON) format. See <b>stats_log</b> and --format.</p>
<p><b>--print-stats</b></p>
<p>Print statistics counter IDs and corresponding values in machine-parsable (tab-separated or JSON) format. See --format.</p>
<p><b>--print-version</b></p>
<p>Print version and don’t do anything else.</p> <h3>Extra options</h3>
<p>When run as a compiler, ccache usually just takes the same command line options as the compiler you are using. The only exception to this is the option --ccache-skip. That option can be used to tell ccache to avoid interpreting the next option in any way and to pass it along to the compiler as-is.</p>

<p><br/>
<b>Note</b></p><p>--ccache-skip currently only tells ccache not to interpret the next <br/> option as a special compiler option — the option will still be included in the direct mode hash.</p>
 <p>The reason this can be important is that ccache does need to parse the command line and determine what is an input filename and what is a compiler option, as it needs the input filename to determine the name of the resulting object file (among other things). The heuristic ccache uses when parsing the command line is that any argument that exists as a file is treated as an input file name. By using --ccache-skip you can force an option to not be treated as an input file name and instead be passed along to the compiler as a command line option.</p>
<p>Another case where --ccache-skip can be useful is if ccache interprets an option specially but shouldn’t, since the option has another meaning for your compiler than what ccache thinks.</p>
<p>See also <b>ignore_options</b>.</p> <h2>CONFIGURATION</h2>
<p>You can customize ccache’s behavior using configuration files and environment variables. Configuration options are processed in the following order of priority (highest first):</p>

<p>1.Command line settings in <i>KEY</i>=<i>VALUE</i> form. Example:</p> <pre>ccache debug=true compiler_check=&quot;%compiler% --version&quot; gcc -c example.c</pre> 
<p>2.Environment variables starting with CCACHE_.</p>

<p>3.A directory-specific configuration file.</p>

<p>4.The cache-specific configuration file.</p>

<p>5.The system-wide configuration file &lt;sysconfdir&gt;/ccache.conf (typically /etc/ccache.conf or /usr/local/etc/ccache.conf).</p>

<p>6.Compile-time defaults.</p>
<p>Exception: If the environment variable CCACHE_CONFIGPATH is set, it specifies the only configuration file that will be read (environment variables and command line settings still apply).</p> <h3>Cache-specific configuration file</h3>
<p>The location of the cache-specific configuration file is determined like this on non-Windows systems:</p>

<p>1.If CCACHE_CONFIGPATH is set, use that path.</p>

<p>2.Otherwise, if the environment variable CCACHE_DIR is set then use $CCACHE_DIR/ccache.conf.</p>

<p>3.Otherwise, if <b>cache_dir</b> is set in the system configuration file then use &lt;cache_dir&gt;/ccache.conf.</p>

<p>4.Otherwise, if there is a legacy $HOME/.ccache directory then use $HOME/.ccache/ccache.conf.</p>

<p>5.Otherwise, if XDG_CONFIG_HOME is set then use $XDG_CONFIG_HOME/ccache/ccache.conf.</p>

<p>6.Otherwise, use $HOME/Library/Preferences/ccache/ccache.conf (macOS) or $HOME/.config/ccache/ccache.conf (other systems).</p>
<p>On Windows, this is the method used to find the configuration file:</p>

<p>1.If CCACHE_CONFIGPATH is set, use that path.</p>

<p>2.Otherwise, if the environment variable CCACHE_DIR is set then use %CCACHE_DIR%/ccache.conf.</p>

<p>3.Otherwise, if <b>cache_dir</b> is set in the system configuration file then use &lt;cache_dir&gt;\ccache.conf. The system-wide configuration on Windows is %ALLUSERSPROFILE%\ccache\ccache.conf by default. The ALLUSERSPROFILE environment variable is usually C:\ProgramData.</p>

<p>4.Otherwise, if there is a legacy %USERPROFILE%\.ccache directory then use %USERPROFILE%\.ccache\ccache.conf.</p>

<p>5.Otherwise, use %LOCALAPPDATA%\ccache\ccache.conf if it exists.</p>

<p>6.Otherwise, use %APPDATA%\ccache\ccache.conf.</p>
<p>See also the <b>cache_dir</b> configuration option for how the cache directory location is determined.</p> <h3>Directory-specific configuration file</h3>
<p>Ccache searches for a ccache.conf file (separate from the cache-specific configuration file described above) in the current working directory or any parent directory. The found file must be owned by the effective user and must not be world-writable; otherwise ccache will abort with an error. The search stops when reaching:</p>

<p>•a directory listed in a &quot;ceiling directory&quot; (by default the user’s home directory)</p>

<p>•a directory that contains a &quot;ceiling marker&quot; (by default .git)</p>

<p>•a directory owned by another user</p>

<p>•a file system boundary (mount point)</p>
<p>By default, the file cannot set &quot;unsafe options&quot;, i.e. those that affect which commands to execute, which files to write (except cache entries) and which remote storage to use. It is possible to allow unsafe options by adding an entry to <b>safe_dirs</b>.</p> <h3>Configuration value syntax</h3>
<p>All configuration values support expansion of environment variables. The syntax is similar to POSIX shell syntax: $VAR or ${VAR}. Both variants will expand to the value of the environment variable VAR.</p>
<p>Two consecutive dollar signs ($$) will expand to a single dollar sign ($).</p> <h3>Configuration file syntax</h3>
<p>Configuration files are in a simple “key = value” format, one option per line. Lines starting with a hash sign are comments. Blank lines are ignored, as is whitespace surrounding keys and values. Example:</p>
 <pre># Set maximum cache size to 10 GB:
max_size = 10GB</pre> <h3>Multi-line values</h3>
<p>Values can span multiple lines using indentation-based continuation. Lines that start with whitespace (spaces or tabs) are treated as continuation lines and are joined to the previous value with a single space. Comments and blank lines within a multi-line value are skipped. For example:</p>
 <pre>ignore_options =
  -Wall
  -Wextra
  # This is a comment within the value
  -pedantic
# This ends the multi-line value
compiler = gcc</pre> <p>This is equivalent to:</p>
 <pre>ignore_options = -Wall -Wextra -pedantic
compiler = gcc</pre> <p>Multi-line values are particularly useful for options that accept multiple items.</p> <h3>Boolean values</h3>
<p>Some configuration options are boolean values (i.e. truth values). In a configuration file, such values must be set to the string <b>true</b> or <b>false</b>. For the corresponding environment variables, the semantics are a bit different:</p>

<p>•A set environment variable means “true” (even if set to the empty string).</p>

<p>•The following case-insensitive negative values are considered an error (instead of surprising the user): <b>0</b>, <b>false</b>, <b>disable</b> and <b>no</b>.</p>

<p>•An unset environment variable means “false”.</p>
<p>Each boolean environment variable also has a negated form starting with CCACHE_NO. For example, CCACHE_COMPRESS can be set to force compression and CCACHE_NOCOMPRESS can be set to force no compression.</p> <h3>Configuration options</h3>
<p>Below is a list of available configuration options. The corresponding environment variable name is indicated in parentheses after each configuration option key.</p>
<p>Options that define a list of paths have their entries separated by ; on Windows and : on other systems.</p>
<p><b>absolute_paths_in_stderr</b> (<b>CCACHE_ABSSTDERR</b>)</p>
<p>This option specifies whether ccache should rewrite relative paths in the compiler’s textual output (standard error and standard output) to absolute paths. This can be useful if you use <b>base_dir</b> with a build system (e.g. CMake with the &quot;Unix Makefiles&quot; generator) that executes the compiler in a different working directory, which makes relative paths in compiler errors or warnings incorrect. The default is false.</p>
<p><b>base_dir</b> (<b>CCACHE_BASEDIR</b>)</p>
<p>This option specifies a list of absolute paths. When set, ccache converts absolute paths to relative paths before hashing, but only for paths that start with one of the specified base directories.</p><p>This enables cache sharing between compilations in different directories, even when the project uses absolute paths. See COMPILING IN DIFFERENT DIRECTORIES_ for more details. When empty (the default), no path rewriting occurs.</p>
<p>Avoid using / as the base directory as this will also rewrite system header paths, which is usually counterproductive.</p>
<p>Example scenario: Alice works in /home/alice/project1/build and compiles like this:</p>
 <pre>ccache gcc -I/usr/include/example -I/home/alice/project2/include -c /home/alice/project1/src/example.c</pre> <p>Here is what ccache will actually execute for different <b>base_dir</b> settings:</p>
 <pre># Current working directory: /home/alice/project1/build
# With base_dir = /:
gcc -I../../../../usr/include/example -I../../project2/include -c ../src/example.c
# With base_dir = /home or /home/alice:
gcc -I/usr/include/example -I../../project2/include -c ../src/example.c
# With base_dir = /home/alice/project1 or /home/alice/project1/src:
gcc -I/usr/include/example -I/home/alice/project2/include -c ../src/example.c</pre> <p>If Bob stores the same projects in /home/bob/stuff and both users set <b>base_dir</b> to /home or /home/$USER, they will share cache hits because the rewritten command lines will be identical:</p>
 <pre># Current working directory: /home/bob/stuff/project1/build
# With base_dir = /home or /home/bob:
gcc -I/usr/include/example -I../../project2/include -c ../src/example.c</pre> <p>Without <b>base_dir</b> there will be a cache miss since the absolute paths will differ. With <b>base_dir</b> set to / there will be a cache miss since the relative path to /usr/include/example will be different. With <b>base_dir</b> set to /home/bob/stuff/project1 there will a cache miss since the path to project2 will be a different absolute path.</p>

<p><br/>
<b>Warning</b></p><p>Rewriting absolute paths to relative is kind of a brittle hack. It <br/> works OK in many cases, but there might be cases where things break. One known issue is that absolute paths are not reproduced in dependency files, which can mess up dependency detection in tools like Make and Ninja. If possible, use relative paths in the first place instead of using <b>base_dir</b>.</p>
 <p><b>cache_dir</b> (<b>CCACHE_DIR</b>)</p>
<p>This option specifies where ccache will keep its cached compiler outputs.</p><p>On non-Windows systems, the default is $HOME/.ccache if such a directory exists, otherwise $XDG_CACHE_HOME/ccache if XDG_CACHE_HOME is set, otherwise $HOME/Library/Caches/ccache (macOS) or $HOME/.cache/ccache (other systems).</p>
<p>On Windows, the default is %USERPROFILE%\.ccache if such a directory exists, otherwise %LOCALAPPDATA%\ccache.</p>

<p><br/>
<b>Warning</b></p><p>Previous ccache versions defaulted to storing the cache in <br/> %APPDATA%\ccache on Windows. This can result in large network file transfers of the cache in domain environments and similar problems. Please check this directory for cache directories and either delete them or the whole directory, or move them to the %LOCALAPPDATA%\ccache directory.</p>
 <p>See also <i>Cache-specific configuration file</i>.</p> <p><b>ceiling_dirs</b> (<b>CCACHE_CEILING_DIRS</b>)</p>
<p>This option specifies absolute directories where ccache will stop searching for a directory-specific configuration file. You might want to set this if accessing files in parent directories is too slow, e.g. on network file systems. The default is to stop looking when reaching the user’s home directory.</p>
<p><b>ceiling_markers</b> (<b>CCACHE_CEILING_MARKERS</b>)</p>
<p>This option specifies one or more file or directory names (separated by ; on Windows, : on other systems). When searching for a directory-specific configuration file, ccache will stop searching parent directories when it reaches a directory containing any of the specified names. The default is .git.</p>
<p><b>compiler</b> (<b>CCACHE_COMPILER</b> or (deprecated) <b>CCACHE_CC</b>)</p>
<p>This option can be used to force the name of the compiler to use. If set to the empty string (which is the default), ccache works it out from the command line.</p>
<p><b>compiler_check</b> (<b>CCACHE_COMPILERCHECK</b>)</p>
<p>By default, ccache includes the modification time (“mtime”) and size of the compiler in the hash to ensure that results retrieved from the cache are accurate. If compiler plugins are used, these plugins will also be added to the hash. This option can be used to select another strategy. Possible values are:</p><p><b>content</b></p>
<p>Hash the content of the compiler binary. This makes ccache very slightly slower compared to <b>mtime</b>, but makes it cope better with compiler upgrades during a build bootstrapping process.</p>
<p><b>mtime</b></p>
<p>Hash the compiler’s mtime and size, which is fast. This is the default.</p>
<p><b>none</b></p>
<p>Don’t hash anything. This may be good for situations where you can safely use the cached results even though the compiler’s mtime or size has changed (e.g. if the compiler is built as part of your build system and the compiler’s source has not changed, or if the compiler only has changes that don’t affect code generation). You should only use <b>none</b> if you know what you are doing.</p>
<p><b>string:value</b></p>
<p>Hash <b>value</b>. This can for instance be a compiler revision number or another string that the build system generates to identify the compiler.</p>
<p><i>a command string</i></p>
<p>Hash the standard output and standard error output of the specified command. The string will be split on whitespace to find out the command and arguments to run. No other interpretation of the command string will be done, except that the special word <b>%compiler%</b> will be replaced with the path to the compiler. Several commands can be specified with ; as the separator. Examples:</p> <pre>%compiler% -v</pre>  <pre>%compiler% -dumpmachine; %compiler% -dumpversion</pre> <p>You should make sure that the specified command is as fast as possible since it will be run once for each ccache invocation.</p>
<p>Identifying the compiler using a command is useful if you want to avoid cache misses when the compiler has been rebuilt but not changed.</p>
<p>Another case is when the compiler (as seen by ccache) actually isn’t the real compiler but another compiler wrapper — in that case, the default <b>mtime</b> method will hash the mtime and size of the other compiler wrapper, which means that ccache won’t be able to detect a compiler upgrade. Using a suitable command to identify the compiler is thus safer, but it’s also slower, so you should consider continue using the <b>mtime</b> method in combination with the <b>prefix_command</b> option if possible. See <i>USING CCACHE WITH OTHER COMPILER WRAPPERS</i>.</p> <p><b>compiler_type</b> (<b>CCACHE_COMPILERTYPE</b>)</p>
<p>Ccache normally guesses the compiler type based on the compiler name. The <b>compiler_type</b> option lets you force a compiler type. This can be useful if the compiler has a non-standard name but is actually one of the known compiler types. Possible values are:</p><p><b>auto</b></p>
<p>Guess one of the types below based on the compiler name (following symlinks). This is the default.</p>
<p><b>clang</b></p>
<p>Clang-based compiler.</p>
<p><b>clang-cl</b></p>
<p>clang-cl.</p>
<p><b>gcc</b></p>
<p>GCC-based compiler.</p>
<p><b>icl</b></p>
<p>Intel compiler on Windows.</p>
<p><b>icx</b></p>
<p>Intel LLVM-based compiler.</p>
<p><b>icx-cl</b></p>
<p>Intel LLVM-based MSVC-compatible compiler.</p>
<p><b>msvc</b></p>
<p>Microsoft Visual C++ (MSVC).</p>
<p><b>nvcc</b></p>
<p>NVCC (CUDA) compiler.</p>
<p><b>other</b></p>
<p>Any compiler other than the known types.</p> <p><b>compression</b> (<b>CCACHE_COMPRESS</b> or <b>CCACHE_NOCOMPRESS</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will compress data it puts in the cache. However, this option has no effect on how files are retrieved from the cache; compressed and uncompressed results will still be usable regardless of this option. The default is true.</p><p>Compression is done using the Zstandard algorithm. The algorithm is fast enough that there should be little reason to turn off compression to gain performance. One exception is if the cache is located on a compressed file system, in which case the compression performed by ccache of course is redundant.</p>
<p>Compression will be disabled if file cloning (the <b>file_clone</b> option) or hard linking (the <b>hard_link</b> option) is enabled.</p> <p><b>compression_level</b> (<b>CCACHE_COMPRESSLEVEL</b>)</p>
<p>This option determines the level at which ccache will compress object files using the real-time compression algorithm Zstandard. It only has effect if <b>compression</b> is enabled (which it is by default). Zstandard is extremely fast for decompression and very fast for compression for lower compression levels. The default is 0.</p><p>Semantics of <b>compression_level</b>:</p>
<p><b>&gt; 0</b></p>
<p>A positive value corresponds to normal Zstandard compression levels. Lower levels (e.g. <b>1</b>) mean faster compression but worse compression ratio. Higher levels (e.g. <b>19</b>) mean slower compression but better compression ratio. The maximum possible value depends on the libzstd version, but at least up to 19 is available for all versions. Decompression speed is essentially the same for all levels. As a rule of thumb, use level 5 or lower since higher levels may slow down compilations noticeably. Higher levels are however useful when recompressing the cache with command line option -X/--recompress.</p>
<p><b>&lt; 0</b></p>
<p>A negative value corresponds to Zstandard’s “ultra-fast” compression levels, which are even faster than level 1 but with less good compression ratios. For instance, level <b>-3</b> corresponds to --fast=3 for the zstd command line tool. In practice, there is little use for levels lower than <b>-5</b> or so.</p>
<p><b>0</b> (default)</p>
<p>The value <b>0</b> means that ccache will choose a suitable level, currently <b>1</b>.</p>
<p>See the <i>Zstandard documentation</i> &lt;https://facebook.github.io/zstd/&gt; for more information.</p> <p><b>cpp_extension</b> (<b>CCACHE_EXTENSION</b>)</p>
<p>This option can be used to force a certain extension for the intermediate preprocessed file. The default is to automatically determine the extension to use for intermediate preprocessor files based on the type of file being compiled, but that sometimes doesn’t work. For example, when using the “aCC” compiler on HP-UX, set the cpp extension to <b>i</b>.</p>
<p><b>debug</b> (<b>CCACHE_DEBUG</b> or <b>CCACHE_NODEBUG</b>, see <i>Boolean values</i> above)</p>
<p>If true, enable the debug mode. The debug mode creates per-object debug files that are helpful when debugging unexpected cache misses. Note however that ccache performance will be reduced slightly. See <i>CACHE DEBUGGING</i> for more information. The default is false.</p>
<p><b>debug_dir</b> (<b>CCACHE_DEBUGDIR</b>)</p>
<p>Specifies where to write per-object debug files if the debug mode is enabled. If set to the empty string, the files will be written next to the object file. If set to a directory, the debug files will be written with full absolute paths in that directory, creating it if needed. The default is the empty string.</p><p>For example, if <b>debug_dir</b> is set to /example, the current working directory is /home/user and the object file is build/output.o then the debug log will be written to /example/home/user/build/output.o.ccache-log. See also <i>CACHE DEBUGGING</i>.</p> <p><b>debug_level</b> (<b>CCACHE_DEBUGLEVEL</b>)</p>
<p>Specifies the amount of information that is written when the debug mode is enabled. See <i>CACHE DEBUGGING</i> for more information. The default is 2.</p>
<p><b>depend_mode</b> (<b>CCACHE_DEPEND</b> or <b>CCACHE_NODEPEND</b>, see <i>Boolean values</i> above)</p>
<p>If true, the depend mode will be used. The default is false. See <i>The depend mode</i>.</p>
<p><b>direct_mode</b> (<b>CCACHE_DIRECT</b> or <b>CCACHE_NODIRECT</b>, see <i>Boolean values</i> above)</p>
<p>If true, the direct mode will be used. The default is true. See <i>The direct mode</i>.</p>
<p><b>disable</b> (<b>CCACHE_DISABLE</b> or <b>CCACHE_NODISABLE</b>, see <i>Boolean values</i> above)</p>
<p>When true, ccache will just call the real compiler, bypassing the cache completely. The default is false.</p><p>It is also possible to disable ccache for a specific source code file by adding the string ccache:disable in a comment in the first 4096 bytes of the file.</p> <p><b>extra_files_to_hash</b> (<b>CCACHE_EXTRAFILES</b>)</p>
<p>This option is a list of paths to files that ccache will include in the hash sum that identifies the build.</p>
<p><b>file_clone</b> (<b>CCACHE_FILECLONE</b> or <b>CCACHE_NOFILECLONE</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will attempt to use file cloning (also known as “copy on write”, “CoW” or “reflinks”) to store and fetch cached compiler results. <b>file_clone</b> has priority over <b>hard_link</b>. The default is false.</p><p>Files stored by cloning cannot be compressed, so the cache size will likely be significantly larger if this option is enabled. However, performance may be improved depending on the use case.</p>
<p>Unlike the <b>hard_link</b> option, <b>file_clone</b> is completely safe to use, but not all file systems support the feature. For such file systems, ccache will fall back to use plain copying (or hard links if <b>hard_link</b> is enabled).</p> <p><b>hard_link</b> (<b>CCACHE_HARDLINK</b> or <b>CCACHE_NOHARDLINK</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will attempt to use hard links to store and fetch cached object files. The default is false.</p><p>Files stored via hard links cannot be compressed, so the cache size will likely be significantly larger if this option is enabled. However, performance may be improved depending on the use case.</p>

<p><br/>
<b>Warning</b></p><p>Do not enable this option unless you are aware of these caveats:</p>
 
<p>•If the resulting file is modified, the file in the cache will also be modified since they share content, which corrupts the cache entry. As of version 4.0, ccache makes stored and fetched object files read-only as a safety measure. Furthermore, a simple integrity check is made for cached object files by verifying that their sizes are correct. This means that mistakes like strip file.o or echo &gt;file.o will be detected even if the object file is made writable, but a modification that doesn’t change the file size will not.</p>

<p>•Programs that don’t expect that files from two different identical compilations are hard links to each other can fail.</p>

<p>•Programs that rely on modification times (like make) can be confused if several users (or one user with several build trees) use the same cache directory. The reason for this is that the object files share i-nodes and therefore modification times. If file.o is in build tree <b>A</b> (hard-linked from the cache) and file.o then is produced by ccache in build tree <b>B</b> by hard-linking from the cache, the modification timestamp will be updated for file.o in build tree <b>A</b> as well. This can retrigger relinking in build tree <b>A</b> even though nothing really has changed.</p> <p><b>hash_dir</b> (<b>CCACHE_HASHDIR</b> or <b>CCACHE_NOHASHDIR</b>, see <i>Boolean values</i> above)</p>
<p>If true (which is the default), ccache will include the current working directory (CWD) in the hash that is used to distinguish two compilations when generating debug info (compiler option -g with variations). Exception: The CWD will not be included in the hash if the compiler options -fdebug-prefix-map or -fdebug-compilation-dir are used appropriately. See also the discussion under <i>COMPILING IN DIFFERENT DIRECTORIES</i>.</p><p>The reason for including the CWD in the hash by default is to prevent a problem with the storage of the current working directory in the debug info of an object file, which can lead ccache to return a cached object file that has the working directory in the debug info set incorrectly.</p>
<p>You can disable this option to get cache hits when compiling the same source code in different directories if you don’t mind that CWD in the debug info might be incorrect.</p> <p><b>ignore_headers_in_manifest</b> (<b>CCACHE_IGNOREHEADERS</b>)</p>
<p>This option is a list of paths to files (or directories with headers) that ccache will <b>not</b> include in the manifest list that makes up the direct mode. Note that this can cause stale cache hits if those headers do indeed change.</p>
<p><b>ignore_options</b> (<b>CCACHE_IGNOREOPTIONS</b>)</p>
<p>This option is a space-delimited list of compiler options that ccache will ignore. Entries in the list can optionally end with an asterisk (*) to matching any option suffix. For example, -fmessage-length=* will match both -fmessage-length=20 and -fmessage-length=70. A matching compiler option will neither be interpreted specially nor be part of the input hash. Ignoring a compiler option from the hash can be useful when you know it doesn’t affect the result (and ccache doesn’t know that), or when it does and you don’t care. See also <i>Extra options</i>.</p>
<p><b>inode_cache</b> (<b>CCACHE_INODECACHE</b> or <b>CCACHE_NOINODECACHE</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will cache source file hashes based on device, inode and timestamps. This reduces the time spent on hashing include files since the result can be reused between compilations. The default is true. The feature requires <b>temporary_dir</b> to be located on a local filesystem of a supported type.</p>
<p><br/>
<b>Note</b></p><p>Support for the inode cache feature on Windows is experimental. On Windows <br/> the default is false.</p>
 <p><b>keep_comments_cpp</b> (<b>CCACHE_COMMENTS</b> or <b>CCACHE_NOCOMMENTS</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will not discard the comments before hashing preprocessor output. The default is false. This can be used to check documentation with -Wdocumentation.</p>
<p><b>libexec_dirs</b> (<b>CCACHE_LIBEXEC_DIRS</b>)</p>
<p>If set, ccache will look for helper programs in these directories instead of the default.</p>
<p><b>log_file</b> (<b>CCACHE_LOGFILE</b>)</p>
<p>If set to a file path, ccache will write information on what it is doing to the specified file. This is useful for tracking down problems.</p><p>If set to <b>syslog</b>, ccache will log using syslog() instead of to a file. If you use rsyslogd, you can add something like this to /etc/rsyslog.conf or a file in /etc/rsyslog.d:</p>
 <pre># log ccache to file
:programname, isequal, &quot;ccache&quot;         /var/log/ccache
# remove from syslog
&amp; ~</pre> <p><b>max_files</b> (<b>CCACHE_MAXFILES</b>)</p>
<p>This option specifies the maximum number of files to keep in the cache. Use 0 for no limit (which is the default). See also <i>CACHE SIZE MANAGEMENT</i>.</p>
<p><b>max_size</b> (<b>CCACHE_MAXSIZE</b>)</p>
<p>This option specifies the maximum size of the cache. Use 0 for no limit. The default value is 5GiB. Available suffixes: kB, MB, GB, TB (decimal) and KiB, MiB, GiB, TiB (binary). The default suffix is GiB. See also <i>CACHE SIZE MANAGEMENT</i>.</p>
<p><b>msvc_dep_prefix</b> (<b>CCACHE_MSVC_DEP_PREFIX</b>)</p>
<p>This option specifies the prefix of included files output for MSVC compiler. The default prefix is “Note: including file:”. If you use a localized compiler, this should be set accordingly.</p>
<p><b>msvc_utf8</b> (<b>CCACHE_MSVC_UTF8</b>)</p>
<p>This option adds /utf-8 to the msvc command line when executing the preprocessor to ensure that filenames are not garbled for non-ascii characters. This implicitly enables /validate-charset and treats the source code as utf-8 which may cause compilation errors if comments in your code have characters in the [128, 255] range for a given Windows system codepage which results in an invalid utf-8 sequence. The default is true.</p>
<p><b>namespace</b> (<b>CCACHE_NAMESPACE</b>)</p>
<p>If set, the namespace string will be added to the hashed data for each compilation. This will make the associated cache entries logically separate from cache entries with other namespaces, but they will still share the same storage space. Cache entries can also be selectively removed from the local cache with the command line option --evict-namespace, potentially in combination with --evict-older-than.</p><p>For instance, if you use the same local cache for several disparate projects, you can use a unique namespace string for each one. This allows you to remove cache entries that belong to a certain project if you stop working with that project.</p> <p><b>path</b> (<b>CCACHE_PATH</b>)</p>
<p>If set, ccache will search directories in this list when looking for the real compiler. If not set, ccache will look for the first executable matching the compiler name in the normal PATH that isn’t a symbolic link to ccache itself.</p>
<p><b>pch_external_checksum</b> (<b>CCACHE_PCH_EXTSUM</b> or <b>CCACHE_NOPCH_EXTSUM</b>, see <i>Boolean values</i> above)</p>
<p>When this option is set, and ccache finds a precompiled header file, ccache will look for a file with the extension “.sum” added (e.g. “pre.h.gch.sum”), and if found, it will hash this file instead of the precompiled header itself to work around the performance penalty of hashing very large files.</p>
<p><b>prefix_command</b> (<b>CCACHE_PREFIX</b>)</p>
<p>This option adds a list of prefixes (separated by space) to the command line that ccache uses when invoking the compiler. See also <i>USING CCACHE WITH OTHER COMPILER WRAPPERS</i>.</p>
<p><b>prefix_command_cpp</b> (<b>CCACHE_PREFIX_CPP</b>)</p>
<p>This option adds a list of prefixes (separated by space) to the command line that ccache uses when invoking the preprocessor.</p>
<p><b>read_only</b> (<b>CCACHE_READONLY</b> or <b>CCACHE_NOREADONLY</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will attempt to use existing cached results, but it will not add new results to any cache backend. Statistics counters will still be updated, though, unless the <b>stats</b> option is set to <b>false</b>.</p><p>If you are using this because your ccache directory is read-only, you need to set <b>temporary_dir</b> since ccache will fail to create temporary files otherwise. You may also want to set <b>stats</b> to <b>false</b> make ccache not even try to update stats files.</p> <p><b>read_only_direct</b> (<b>CCACHE_READONLY_DIRECT</b> or <b>CCACHE_NOREADONLY_DIRECT</b>, see <i>Boolean values</i> above)</p>
<p>Just like <b>read_only</b> except that ccache will only try to retrieve results from the cache using the direct mode, not the preprocessor mode. See documentation for <b>read_only</b> regarding using a read-only ccache directory.</p>
<p><b>recache</b> (<b>CCACHE_RECACHE</b> or <b>CCACHE_NORECACHE</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will not use any previously stored result. New results will still be cached, possibly overwriting any pre-existing results.</p>
<p><b>remote_only</b> (<b>CCACHE_REMOTE_ONLY</b> or <b>CCACHE_NOREMOTE_ONLY</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will only use remote storage. The default is false. Note that cache statistics counters will still be kept in the local cache directory unless <b>stats</b> is false. See also <i>Storage interaction</i>.</p>
<p><b>remote_storage</b> (<b>CCACHE_REMOTE_STORAGE</b>)</p>
<p>This option specifies one or several storage backends (separated by whitespace) to query after checking the local cache (unless <b>remote_only</b> is true). See <i>REMOTE STORAGE BACKENDS</i> for documentation of syntax and available backends.</p><p>Examples:</p>
 <pre>remote_storage = file:/shared/nfs/directory+`
remote_storage =
  file:///shared/nfs/one read-only
  file:///shared/nfs/two
remote_storage = file:///Z:/example/windows/folder
remote_storage = http://example.com/cache
remote_storage = redis://example.com</pre> 
<p><br/>
<b>Note</b></p><p>In previous ccache versions this option was called <b>secondary_storage</b> <br/> (<b>CCACHE_SECONDARY_STORAGE</b>), which can still be used as an alias.</p>
 <p><b>reshare</b> (<b>CCACHE_RESHARE</b> or <b>CCACHE_NORESHARE</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will write results to remote storage even for local storage cache hits. The default is false.</p>
<p><b>response_file_format</b> (<b>CCACHE_RESPONSE_FILE_FORMAT</b>)</p>
<p>Ccache normally guesses the response file format based on the compiler type. The <b>response_file_format</b> option lets you force the response file quoting behavior. This can be useful if the compiler supports both POSIX and Windows response file quoting. Possible values are:</p><p><b>auto</b></p>
<p>Guess one of the formats below based on the compiler type. This is the default.</p>
<p><b>posix</b></p>
<p>POSIX quoting behavior.</p>
<p><b>windows</b></p>
<p>Windows quoting behavior.</p> <p><b>safe_dirs</b> (<b>CCACHE_SAFE_DIRS</b>)</p>
<p>List of trusted directories for which directory-specific configuration files are allowed to set &quot;unsafe options&quot; (see Directory-specific configuration file). The default is empty.</p><p>Allowed list values: * matches any directory. An absolute path ending with /* matches any subdirectory (at any depth) under that path. An absolute path not ending in /* matches only that directory.</p> <p><b>sloppiness</b> (<b>CCACHE_SLOPPINESS</b>)</p>
<p>By default, ccache tries to give as few false cache hits as possible. However, in certain situations it’s possible that you know things that ccache can’t take for granted. This option makes it possible to tell ccache to relax some checks in order to increase the hit rate. Available values (separated by whitespace or comma):</p><p><b>clang_index_store</b></p>
<p><b>Use case</b>: Xcode projects with varying index store paths.
<br/>
<b>Effect</b>: Ignores the -index-store-path and -index-unit-output-path options when hashing.
<br/>
<b>Trade-off</b>: Index won’t update correctly on cache hits.</p>
<p><b>file_stat_matches</b></p>
<p><b>Use case</b>: When file content checking is too slow.
<br/>
<b>Effect</b>: Uses file timestamps instead of content for cache validation.
<br/>
<b>Trade-off</b>: May miss content changes with identical timestamps.</p>
<p><b>file_stat_matches_ctime</b></p>
<p><b>Use case</b>: When controlling file timestamps manually.
<br/>
<b>Effect</b>: Ignores status change time when file_stat_matches is enabled.
<br/>
<b>Trade-off</b>: May miss some file system changes.</p>
<p><b>gcno_cwd</b></p>
<p><b>Use case</b>: Code coverage builds in different directories.
<br/>
<b>Effect</b>: Ignores current directory when creating .gcno files (-ftest-coverage). Also disables hashing of the current working directory if -fprofile-abs-path is used.
<br/>
<b>Trade-off</b>: Directory information in coverage files may be incorrect.</p>
<p><br/>
<b>Note</b></p><p>No effect with --coverage (it implies -fprofile-arcs).</p>
 <p><b>incbin</b></p>
<p><b>Use case</b>: Projects using assembly .incbin directives.
<br/>
<b>Effect</b>: Allows caching files with .incbin directives.
<br/>
<b>Trade-off</b>: Won’t detect changes to included binary files.</p>
<p><b>include_file_ctime</b></p>
<p><b>Use case</b>: Build systems that modify file timestamps frequently.
<br/>
<b>Effect</b>: Ignores file status change time when checking for recent modifications.
<br/>
<b>Trade-off</b>: May miss recent changes to source files.</p>
<p><b>include_file_mtime</b></p>
<p><b>Use case</b>: Build systems that modify file timestamps frequently.
<br/>
<b>Effect</b>: Ignores file modification time when checking for recent changes.
<br/>
<b>Trade-off</b>: May miss recent modifications to source files.</p>
<p><b>ivfsoverlay</b></p>
<p><b>Use case</b>: Xcode projects mixing Objective-C and Swift.
<br/>
<b>Effect</b>: Ignores -ivfsoverlay virtual filesystem option.
<br/>
<b>Trade-off</b>: May not detect VFS-related changes.</p>
<p><b>locale</b></p>
<p><b>Use case</b>: Builds in environments with varying locale settings.
<br/>
<b>Effect</b>: Ignores locale environment variables (LANG, LC_ALL, LC_CTYPE, LC_MESSAGES).
<br/>
<b>Trade-off</b>: Compiler warning messages may vary between cached and fresh builds.</p>
<p><b>modules</b></p>
<p><b>Use case</b>: Clang builds using -fmodules.
<br/>
<b>Effect</b>: Allows caching when C++ modules are used.
<br/>
<b>Trade-off</b>: May not detect changes in module internal state.</p><p>See <i>C++ MODULES</i> for details.</p> <p><b>pch_defines</b></p>
<p><b>Use case</b>: Projects with precompiled headers.
<br/>
<b>Effect</b>: Relaxes checking of #define directives in precompiled headers.
<br/>
<b>Trade-off</b>: May not detect some macro definition changes.</p><p>See <i>PRECOMPILED HEADERS</i> for details.</p> <p><b>random_seed</b></p>
<p><b>Use case</b>: Builds with varying -frandom-seed values.
<br/>
<b>Effect</b>: Ignores random seed values in compilation hash.
<br/>
<b>Trade-off</b>: Builds may not be fully reproducible.</p>
<p><b>system_headers</b></p>
<p><b>Use case</b>: Systems with frequently changing system headers.
<br/>
<b>Effect</b>: Only tracks non-system headers in direct mode.
<br/>
<b>Trade-off</b>: Won’t detect system header changes that affect compilation.
<br/>
<b>Limitations</b>: Only supported for GCC-like compilers (not MSVC). System headers are still checked in preprocessor mode.</p><p>See also <b>ignore_headers_in_manifest</b>.</p> <p><b>time_macros</b></p>
<p><b>Use case</b>: Code using time macros but values don’t matter.
<br/>
<b>Effect</b>: Ignores __DATE__, __TIME__, and __TIMESTAMP__ in source.
<br/>
<b>Trade-off</b>: Time values in output will be from cached compilation.</p> <p><b>stats</b> (<b>CCACHE_STATS</b> or <b>CCACHE_NOSTATS</b>, see <i>Boolean values</i> above)</p>
<p>If true, ccache will update the statistics counters on each compilation. The default is true. If false, <i>automatic cleanup</i> will be disabled as well.</p>
<p><b>stats_log</b> (<b>CCACHE_STATSLOG</b>)</p>
<p>If set to a file path, ccache will write statistics counter updates to the specified file. This is useful for getting statistics for individual builds. To show a summary of the current stats log, use ccache --show-log-stats.</p>
<p><br/>
<b>Note</b></p><p>Lines in the stats log starting with a hash sign (#) are comments.</p>
 <p><b>temporary_dir</b> (<b>CCACHE_TEMPDIR</b>)</p>
<p>This option specifies where ccache will put temporary files. The default is $XDG_RUNTIME_DIR/ccache-tmp (typically /run/user/&lt;UID&gt;/ccache-tmp) if XDG_RUNTIME_DIR is set and the directory exists, otherwise &lt;cache_dir&gt;/tmp.</p>
<p><br/>
<b>Note</b></p><p>In previous versions of ccache, <b>CCACHE_TEMPDIR</b> had to be on the same <br/> filesystem as the CCACHE_DIR path, but this requirement has been relaxed.</p>
 <p><b>umask</b> (<b>CCACHE_UMASK</b>)</p>
<p>This option (an octal integer) specifies the umask for files and directories in the cache directory. This is mostly useful when you wish to share your cache with other users.</p> <h3>Disabling ccache</h3>
<p>To disable ccache completely for all invocations, set <b>disable = true</b> (CCACHE_DISABLE=1). You can also disable ccache for a certain source code file by adding the string ccache:disable in a comment in the first 4096 bytes of the file. In the latter case the Ccache disabled statistics counter will be increased.</p> <h2>REMOTE STORAGE BACKENDS</h2>
<p>The <b>remote_storage</b> option lets you configure ccache to use one or several remote storage backends. By default, the local cache directory located in <b>cache_dir</b> will be queried first and remote storage second, but <b>remote_only</b> can be set to true to disable local storage. Note that cache statistics counters will still be kept in the local cache directory — remote storage backends only store compilation results and manifests.</p> <h3>Storage helper process</h3>
<p>ccache can spawn a long-lived local storage helper process (installed separately) to handle communication with the remote storage. Storage helpers keep remote connections up for efficiency and terminate after a while on inactivity.</p>
<p>The storage helper program is called ccache-storage-&lt;scheme&gt;, where &lt;scheme&gt; is the scheme part of a URL, e.g. https. The program can be placed in these locations (in priority order):</p>

<p>1.In a location specified by the <b>helper</b> property (see below).</p>

<p>2.In a libexec directory.</p>

<p>3.Next to the ccache executable.</p>

<p>4.In $PATH.</p>
<p>If the program is not found, ccache falls back to one of the builtin backends if available, otherwise ccache exits with an error.</p> <h3>Configuration syntax</h3>
<p>A remote storage backend is specified by a URL and can be followed by a whitespace-separated list of properties (<i>key</i>=<i>value</i><i>) and custom attributes</i> <i>(</i>@<i>key</i>=<i>value</i><i>). A missing </i>=<i>value</i><i> is shorthand for setting the value to</i> <i></i><b>true</b><i>. Values must be</i> <i></i><i>percent-encoded</i><i> &lt;https://en.wikipedia.org/wiki/Percent-encoding&gt;</i> <i>if they contain</i> <i></i>%<i>, </i>|<i> or whitespace characters. For compatibility with older ccache versions,</i> <i></i>|<i> characters are treated as spaces.</i></p> <h3>Properties</h3>
<p>•<b>data-timeout</b>: Timeout for send/receive data transfer. Resets whenever data is received or can be sent. Default: 10s.</p>

<p>•<b>helper</b>: Override which storage helper to spawn (either a filename or a full path). This is mainly useful when developing or testing new helpers.</p>

<p>•<b>idle-timeout</b>: Timeout for the helper process to wait before exiting after client inactivity (0s: stay up indefinitely). Default: 10m.</p>

<p>•<b>read-only</b>: If <b>true</b>, only read from this backend, don’t write. The default is <b>false</b>.</p>

<p>•<b>request-timeout</b>: Timeout for the whole request. Default: 1m.</p>

<p>•<b>shards</b>: A comma-separated list of names for sharding (partitioning) the cache entries using <i>Rendezvous hashing</i> &lt;https://en.wikipedia.org/wiki/Rendezvous_hashing&gt;, typically to spread the cache over a server cluster. When set, the storage URL must contain an asterisk (*), which will be replaced by one of the shard names to form a real URL. A shard name can optionally have an appended weight within parentheses to indicate how much of the key space should be associated with that shard. A shard with weight <b>w</b> will contain <b>w</b>/<b>S</b> of the cache, where <b>S</b> is the sum of all shard weights. A weight could for instance be set to represent the available memory for a memory cache on a specific server. The default weight is <b>1</b>.</p><p>Examples:</p>

<p>•http://cache-*.example.com shards=<a href="/docs/linux/man/3-a/">a</a>(3),b(1),c(1.5) will put 55% (3/5.5) of the cache on http://cache-a.example.com, 18% (1/5.5) on http://cache-b.example.com and 27% (1.5/5.5) on http://cache-c.example.com.</p>

<p>•http://example.com/* shards=alpha,beta will put 50% of the cache on http://example.com/alpha and 50% on http://example.com/beta.</p> <p>Timeouts can be specified with an ms (milliseconds), s (seconds), m (minutes), h (hours) or d (days) suffix.</p> <h3>Custom attributes</h3>
<p>Custom attributes on the form <i>@key</i>=<i>value</i><i> are specific to each storage</i> <i>helper implementation. See the backend’s documentation for which attributes are</i> <i>available. Examples:</i></p>

<p>•file:///example/directory @umask=002 @update-mtime=true</p>

<p>•https://example.com/path @bearer-token=deadbeef</p> <h3>Storage interaction</h3>
<p>The table below describes the interaction between local and remote storage on cache hits and misses if <b>remote_only</b> is false (which is the default):</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b></b><b>Local storage</b><b></b></td> <td style="vertical-align: top;"><b></b><b>Remote storage</b><b></b></td> <td style="vertical-align: top;"><b></b><b>What happens</b><b></b></td> </tr> <tr> <td style="vertical-align: top;">miss</td> <td style="vertical-align: top;">miss</td> <td style="vertical-align: top;">Compile, write to local, write to remote[1]</td> </tr> <tr> <td style="vertical-align: top;">miss</td> <td style="vertical-align: top;">hit</td> <td style="vertical-align: top;">Read from remote, write to local</td> </tr> <tr> <td style="vertical-align: top;">hit</td> <td style="vertical-align: top;">-</td> <td style="vertical-align: top;">Read from local, don’t write to remote[2]</td> </tr>
</table>

<p>[1] Unless remote storage has property read-only=true. <br/> [2] Unless local storage is set to share its cache hits with the <b>reshare</b> option.</p>
<p>If <b>remote_only</b> is true:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b></b><b>Local storage</b><b></b></td> <td style="vertical-align: top;"><b></b><b>Remote storage</b><b></b></td> <td style="vertical-align: top;"><b></b><b>What happens</b><b></b></td> </tr> <tr> <td style="vertical-align: top;">-</td> <td style="vertical-align: top;">miss</td> <td style="vertical-align: top;">Compile, write to remote, don’t write to local</td> </tr> <tr> <td style="vertical-align: top;">-</td> <td style="vertical-align: top;">hit</td> <td style="vertical-align: top;">Read from remote, don’t write to local</td> </tr>
</table>
 <h3>File storage backend</h3>
<p>URL format: file:DIRECTORY or file://[HOST]DIRECTORY</p>
<p>This backend stores data as separate files in a directory structure below <b>DIRECTORY</b>, similar (but not identical) to the local cache storage. A typical use case for this backend would be sharing a cache on an NFS directory. <b>DIRECTORY</b> must start with a slash. <b>HOST</b> can be the empty string or localhost. On Windows, <b>HOST</b> can also be the name of a server hosting a shared folder.</p>

<p><br/>
<b>Important</b></p><p>ccache will not perform any cleanup of the storage — that has to be <br/> done by other means, for instance by running ccache --trim-dir periodically.</p>
 <p>Examples:</p>

<p>•file:/shared/nfs/directory</p>

<p>•file:///shared/nfs/directory @umask=002 @update-mtime=true</p>

<p>•file:///Z:/example/windows/folder</p>

<p>•file://example.com/shared/ccache%20folder</p>
<p>Optional attributes:</p>

<p>•<b>@layout</b>: How to store file under the cache directory. Available values:</p>
<p>•<b>flat</b>: Store all files directly under the cache directory.</p>

<p>•<b>subdirs</b>: Store files in 256 subdirectories of the cache directory.</p>
<p>The default is <b>subdirs</b>.</p> 
<p>•<b>@umask</b>: This attribute (an octal integer) overrides the umask to use for files and directories in the cache directory.</p>

<p>•<b>@update-mtime</b>: If <b>true</b>, update the modification time (mtime) of cache entries that are read. The default is <b>false</b>.</p> <h3>CRSH storage backend</h3>
<p>URL format: crsh:IPC_ENDPOINT</p>
<p>This backend connects to an already running ccache storage helper (CRSH) process listening on IPC_ENDPOINT (Unix socket path or Windows named pipe). The use case for this is mainly when developing or debugging a storage helper, or in special setups where the helper program is started and managed externally.</p>
<p>Examples:</p>

<p>•crsh:/path/to/your.sock (Unix socket)</p>

<p>•crsh:name-of-your-pipe (Windows named pipe)</p> <h3>HTTP storage backend</h3>
<p><br/>
<b>Warning</b></p><p>Built-in support for the HTTP protocol will likely be removed in a <br/> future ccache release.</p>
 <p>URL format: http://HOST[:PORT][/PATH]</p>
<p>This backend stores data in an HTTP-compatible server. The required HTTP methods are GET, PUT and DELETE.</p>

<p><br/>
<b>Important</b></p><p>ccache will not perform any cleanup of the storage — that has to be <br/> done by other means, for instance by running ccache --trim-dir periodically.</p>
 
<p><br/>
<b>Note</b></p><p>HTTPS is not supported.</p>
 
<p><br/>
<b>Tip</b></p><p>See <br/> <i>How to set up HTTP storage</i> &lt;https://ccache.dev/howto/http-storage.html&gt; for hints on how to set up an HTTP server for use with ccache.</p>
 <p>Examples:</p>

<p>•http://localhost</p>

<p>•http://someusername:p4ssw0rd@example.com/cache/</p>

<p>•http://localhost:8080 @layout=bazel</p>
<p>Optional attributes:</p>

<p>•<b>@bearer-token</b>: Bearer token used to authorize the HTTP requests.</p>

<p>•<b>@keep-alive</b>: If <b>true</b>, keep the HTTP connection to the storage server open to avoid reconnects. The default is <b>true</b>.</p>

<p>•<b>@layout</b>: How to map key names to the path part of the URL. Available values:</p>
<p>•<b>bazel</b>: Store values in a format compatible with the Bazel HTTP caching protocol. More specifically, the entries will be stored as 64 hex digits under the /ac/ part of the cache.</p>
<p><br/>
<b>Note</b></p><p>You may have to disable verification of action cache values in the server <br/> for this to work since ccache entries are not valid action result metadata values.</p>
 
<p>•<b>flat</b>: Append the key directly to the path part of the URL (with a leading slash if needed).</p>

<p>•<b>subdirs</b>: Append the first two characters of the key to the URL (with a leading slash if needed), followed by a slash and the rest of the key. This divides the entries into 256 buckets.</p>
<p>The default is <b>subdirs</b>.</p> 
<p>•<b>@header</b>: Add the key=value pair to the HTTP headers of the request. For example: @header=Content-Type=application/octet-stream adds &quot;Content-Type: application/octet-stream&quot; to the HTTP headers of the request.</p> <h3>Redis storage backend</h3>
<p><br/>
<b>Warning</b></p><p>Built-in support for the Redis protocol will likely be removed in a <br/> future ccache release.</p>
 <p>URL formats:</p>
<p>redis://[[USERNAME:]PASSWORD@]HOST[:PORT][/DBNUMBER] <br/> redis+unix:SOCKET_PATH[?db=DBNUMBER] <br/> redis+unix://[[USERNAME:]PASSWORD@localhost]SOCKET_PATH[?db=DBNUMBER]</p>
<p>This backend stores data in a <i>Redis</i> &lt;https://redis.io&gt; (or Redis-compatible) server. There are implementations for both memory-based and disk-based storage. <b>PORT</b> defaults to <b>6379</b> and <b>DBNUMBER</b> defaults to <b>0</b>.</p>

<p><br/>
<b>Note</b></p><p>ccache will not perform any cleanup of the Redis storage, but you can <br/> <i>configure LRU eviction</i> &lt;https://redis.io/topics/lru-cache&gt;.</p>
 
<p><br/>
<b>Tip</b></p><p>See <br/> <i>How to set up Redis</i> &lt;https://ccache.dev/howto/redis-storage.html&gt; storage&quot; for hints on setting up a Redis server for use with ccache.</p>
 
<p><br/>
<b>Tip</b></p><p>You can set up a cluster of Redis servers using the shards property <br/> described in <i>REMOTE STORAGE BACKENDS</i>.</p>
 <p>Examples:</p>

<p>•redis://localhost</p>

<p>•redis://p4ssw0rd@cache.example.com:6379/0</p>

<p>•redis+unix:/run/redis.sock</p>

<p>•redis+unix:///run/redis.sock</p>

<p>•redis+unix://p4ssw0rd@localhost/run/redis.sock?db=0</p> <h2>CACHE SIZE MANAGEMENT</h2>
<p>By default, ccache has a 5 GB limit on the total size of files in the cache and no limit on the number of files. You can set different limits using the command line options -M/--max-size and -F/--max-files. Use the -s/--show-stats option to see the cache size and the currently configured limits (in addition to other various statistics).</p>
<p>Cleanup can be triggered in two different ways: automatic and manual.</p> <h3>Automatic cleanup</h3>
<p>After a new compilation result has been stored in the local cache, ccache will trigger an automatic cleanup if <b>max_size</b> or <b>max_files</b> is exceeded. The cleanup removes cache entries in approximate LRU (least recently used) order based on the modification time (mtime) of files in the cache. For this reason, ccache updates mtime of the cache files read on a cache hit to mark them as recently used.</p>
<p>For performance reasons only entries in a subset of the cache are considered when automatic cleanup is triggered, so the oldest entries aren’t always removed first but the overall behavior approximates LRU over time.</p> <h3>Manual cleanup</h3>
<p>Run ccache --cleanup to force cleanup of the whole cache. This will recalculate the cache size information and make sure that the cache size does not exceed <b>max_size</b> and <b>max_files</b>.</p>
<p>Note that there is no guarantee that only the oldest entries are evicted, as discussed in <i>Automatic cleanup</i> above. To evict based on age use ccache --evict-older-than AGE.</p> <h2>CACHE COMPRESSION</h2>
<p>By default, ccache compresses all cached data using the <i>Zstandard</i> &lt;http://zstd.net&gt; (zstd) algorithm at compression level 1. This algorithm is fast enough that compression rarely impacts performance. You might want to disable compression only if your cache is stored on an already-compressed filesystem, where ccache’s compression would be redundant.</p>
<p>For configuration details, see <b>compression</b> and <b>compression_level</b>.</p>
<p>Use ccache --show-compression to display compression information. Example output:</p>
 <pre>Total data:           14.8 GB (16.0 GB disk blocks)
Compressed data:      11.3 GB (30.6% of original size)
  Original size:      36.9 GB
  Compression ratio: 3.267 x  (69.4% space savings)
Incompressible data:   3.5 GB</pre> <p>Notes:</p>

<p>•<b>Disk blocks</b>: The actual cache size accounting for filesystem block size. This should match the &quot;Cache size&quot; from ccache --show-stats.</p>

<p>•<b>Compressed data</b>: Result and manifest files stored in the cache.</p>

<p>•<b>Incompressible data</b>: Files stored without compression (due to <b>file_clone</b> or <b>hard_link</b> settings) or legacy files from older ccache versions.</p>

<p>•<b>Compression ratio</b>: Affected by <b>compression_level</b>.</p>
<p>You can recompress cached data to different compression levels using ccache --recompress. Only files with different compression levels than the target will be recompressed.</p> <h2>CACHE STATISTICS</h2>
<p>ccache --show-stats shows a summary of statistics, including cache size, cleanups (number of performed cleanups, either implicitly due to a cache size limit being reached or due to explicit ccache -c calls), overall hit rate, hit rate for direct/preprocessed modes and hit rate for local and remote storage.</p>
<p>The statistics counters are not used by ccache itself during builds. This means that you can safely reset them at any time using ccache --zero-stats without affecting the build process. For example, you might reset them before a build so that ccache --show-stats will only summarize the results from that specific build. Alternatively, you can set <b>stats_log</b> before starting the build and then run ccache --show-log-stats afterward to view build-specific statistics. This approach allows the statistics counters to continue tracking the entire lifetime of the cache while still giving you detailed information for individual builds. Another advantage of <b>stats_log</b> is that it collects statistics without interference from other concurrent builds that access the same cache.</p>
<p>The summary also includes counters called “Errors” and “Uncacheable”, which are sums of more detailed counters. To see those detailed counters, use the -v/--verbose flag. The verbose mode can show the following counters:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b></b><b>Counter</b><b></b></td> <td style="vertical-align: top;"><b></b><b>Description</b><b></b></td> </tr> <tr> <td style="vertical-align: top;">Autoconf compile/link</td> <td style="vertical-align: top;">Uncacheable compilation or linking by an Autoconf test.</td> </tr> <tr> <td style="vertical-align: top;">Bad compiler arguments</td> <td style="vertical-align: top;">Malformed compiler argument, e.g. missing a value for a compiler option that requires an argument or failure to read a file specified by a compiler option argument.</td> </tr> <tr> <td style="vertical-align: top;">Called for linking</td> <td style="vertical-align: top;">The compiler was called for linking, not compiling. Ccache only supports compilation of a single file, i.e. calling the compiler with the -c option to produce a single object file from a single source file.</td> </tr> <tr> <td style="vertical-align: top;">Called for preprocessing</td> <td style="vertical-align: top;">The compiler was called for preprocessing, not compiling.</td> </tr> <tr> <td style="vertical-align: top;">Ccache disabled</td> <td style="vertical-align: top;">Ccache was disabled by a ccache:disable string in the source code file.</td> </tr> <tr> <td style="vertical-align: top;">Could not use modules</td> <td style="vertical-align: top;">Preconditions for using C++ MODULES were not fulfilled.</td> </tr> <tr> <td style="vertical-align: top;">Could not use precompiled header</td> <td style="vertical-align: top;">Preconditions for using precompiled headers were not fulfilled.</td> </tr> <tr> <td style="vertical-align: top;">Could not read or parse input file</td> <td style="vertical-align: top;">An input file could not be read or parsed (see the debug log for details).</td> </tr> <tr> <td style="vertical-align: top;">Could not write to output file</td> <td style="vertical-align: top;">The output path specified with -o could not be written to.</td> </tr> <tr> <td style="vertical-align: top;">Compilation failed</td> <td style="vertical-align: top;">The compilation failed. No result stored in the cache.</td> </tr> <tr> <td style="vertical-align: top;">Compiler check failed</td> <td style="vertical-align: top;">A compiler check program specified by <b>compiler_check</b> (<b>CCACHE_COMPILERCHECK</b>) failed.</td> </tr> <tr> <td style="vertical-align: top;">Compiler output file missing</td> <td style="vertical-align: top;">One of the files expected to be produced by the compiler was missing after compilation.</td> </tr> <tr> <td style="vertical-align: top;">Compiler produced empty output</td> <td style="vertical-align: top;">The compiler’s output file (typically an object file) was empty after compilation.</td> </tr> <tr> <td style="vertical-align: top;">Could not find the compiler</td> <td style="vertical-align: top;">The compiler to execute could not be found.</td> </tr> <tr> <td style="vertical-align: top;">Error hashing extra file</td> <td style="vertical-align: top;">Failure reading a file specified by <b>extra_files_to_hash</b> (<b>CCACHE_EXTRAFILES</b>).</td> </tr> <tr> <td style="vertical-align: top;">Forced recache</td> <td style="vertical-align: top;"><b>CCACHE_RECACHE</b> was used to overwrite an existing result.</td> </tr> <tr> <td style="vertical-align: top;">Input file modified during compilation</td> <td style="vertical-align: top;">An input file was modified during compilation.</td> </tr> <tr> <td style="vertical-align: top;">Internal error</td> <td style="vertical-align: top;">Unexpected failure, e.g. due to problems reading/writing the cache.</td> </tr> <tr> <td style="vertical-align: top;">Missing cache file</td> <td style="vertical-align: top;">A file was unexpectedly missing from the cache. This only happens in rare situations, e.g. if one ccache instance is about to get a file from the cache while another instance removed the file as part of cache cleanup.</td> </tr> <tr> <td style="vertical-align: top;">Multiple source files</td> <td style="vertical-align: top;">The compiler was called to compile multiple source files in one go. This is not supported by ccache.</td> </tr> <tr> <td style="vertical-align: top;">No input file</td> <td style="vertical-align: top;">No input file was specified to the compiler.</td> </tr> <tr> <td style="vertical-align: top;">Output to stdout</td> <td style="vertical-align: top;">The compiler was instructed to write its output to standard output using -o -. This is not supported by ccache.</td> </tr> <tr> <td style="vertical-align: top;">Preprocessing failed</td> <td style="vertical-align: top;">Preprocessing the source code using the compiler’s -E option failed.</td> </tr> <tr> <td style="vertical-align: top;">Unsupported code directive</td> <td style="vertical-align: top;">Code like the assembler .incbin directive was found. This is not supported by ccache.</td> </tr> <tr> <td style="vertical-align: top;">Unsupported compiler option</td> <td style="vertical-align: top;">A compiler option not supported by ccache was found.</td> </tr> <tr> <td style="vertical-align: top;">Unsupported environment variable</td> <td style="vertical-align: top;">An environment variable not supported by ccache was set.</td> </tr> <tr> <td style="vertical-align: top;">Unsupported source encoding</td> <td style="vertical-align: top;">Source file (or an included header) has unsupported encoding. ccache currently requires UTF-8-encoded source code for MSVC when msvc_utf8 is true.</td> </tr> <tr> <td style="vertical-align: top;">Unsupported source language</td> <td style="vertical-align: top;">A source language e.g. specified with -x was unsupported by ccache.</td> </tr>
</table>
 <h2>HOW CCACHE WORKS</h2>
<p>Ccache detects when you’re compiling the same code and reuses previously stored output. It works by creating a unique hash (the “input hash”) from various information that affects the compilation. When the same hash is encountered again, ccache can supply all the correct compiler outputs from the cache.</p>
<p>For hashing, ccache uses <i>BLAKE3</i> &lt;https://blake3.io&gt;, a fast cryptographic hash algorithm. For data integrity, cached data is protected with <i>XXH3</i> &lt;https://xxhash.com&gt; checksums to detect corruption.</p>
<p>Ccache has two strategies for gathering the information used to create cache lookup keys:</p>

<p>•<b>Preprocessor mode</b>: Ccache runs the preprocessor on the source code and hashes the result.</p>

<p>•<b>Direct mode</b>: Ccache hashes the source code and include files directly.</p>
<p>Direct mode is generally faster because it avoids the overhead of running the preprocessor.</p>
<p>When direct mode doesn’t find a cached result (cache miss), ccache falls back to preprocessor mode unless <b>depend mode</b> is enabled. In depend mode, ccache never runs the preprocessor, even on cache misses. See <i>The depend mode</i> for details.</p> <h3>Common hashed information</h3>
<p>The following information is always included in the hash:</p>

<p>•the extension used by the compiler for a file with preprocessor output (normally .i for C code and .ii for C++ code)</p>

<p>•the compiler’s size and modification time (or other compiler-specific information specified by <b>compiler_check</b>)</p>

<p>•the name of the compiler</p>

<p>•the current directory (if <b>hash_dir</b> is enabled)</p>

<p>•contents of files specified by <b>extra_files_to_hash</b> (if any)</p> <h3>The preprocessor mode</h3>
<p>In the preprocessor mode, the hash is formed of the common information and:</p>

<p>•the preprocessor output from running the compiler with -E</p>

<p>•the command line options except those that affect include files (-I, -include, -D, etc; the theory is that these command line options will change the preprocessor output if they have any effect at all)</p>

<p>•any standard error output generated by the preprocessor</p>
<p>Based on the hash, the cached compilation result can be looked up directly in the cache.</p> <h3>The direct mode</h3>
<p>In the direct mode, the hash is formed of the common information and:</p>

<p>•the input source file</p>

<p>•the compiler options</p>
<p>Based on the hash, a data structure called “manifest” is looked up in the cache. The manifest contains:</p>

<p>•references to cached compilation results (object file, dependency file, etc) that were produced by previous compilations that matched the hash</p>

<p>•paths to the include files that were read at the time the compilation results were stored in the cache</p>

<p>•hash sums of the include files at the time the compilation results were stored in the cache</p>
<p>The current contents of the include files are then hashed and compared to the information in the manifest. If there is a match, ccache knows the result of the compilation. If there is no match, ccache falls back to running the preprocessor. The output from the preprocessor is parsed to find the include files that were read. The paths and hash sums of those include files are then stored in the manifest along with information about the produced compilation result.</p>
<p>There is a catch with the direct mode: header files that were used by the compiler are recorded, but header files that were <b>not</b> used, but would have been used if they existed, are not. To mitigate this problem, ccache records whether directories specified with -I and similar exist at the time of compilation, which handles most cases. Still, when ccache checks if a result can be taken from the cache, it currently can’t check with 100% accuracy if the existence of a new header file should invalidate the result. In practice, the direct mode is safe to use in the absolute majority of cases.</p>
<p>The direct mode will be disabled if any of the following holds:</p>

<p>•<b>direct_mode</b> is false</p>

<p>•a modification time of one of the include files is too new (needed to avoid a race condition)</p>

<p>•a compiler option not supported by the direct mode is used, for example:</p>
<p>•a -Wp,* compiler option other than -Wp,-MD,&lt;path&gt;, -Wp,-MMD,&lt;path&gt;, -Wp,-D&lt;macro[=defn]&gt; or -Wp,-U&lt;macro&gt;</p>

<p>•most uses of -Xpreprocessor</p> 
<p>•the string __TIME__ is present in the source code</p> <h3>The depend mode</h3>
<p>If the depend mode is enabled, ccache will not use the preprocessor at all. The hash used to identify results in the cache will be based on the direct mode hash described above plus information about include files read from the dependency list generated by MSVC with /showIncludes, or the dependency file generated by other compilers with -MD or -MMD.</p>
<p>Advantages:</p>

<p>•The ccache overhead of a cache miss will be much smaller.</p>

<p>•Not running the preprocessor at all can be good if compilation is performed remotely, for instance when using distcc or similar; ccache then won’t make potentially costly preprocessor calls on the local machine.</p>
<p>Disadvantages:</p>

<p>•The cache hit rate will likely be lower since any change to compiler options or source code will make the hash different. Compare this with the default setup where ccache will fall back to the preprocessor mode, which is tolerant to some types of changes of compiler options and source code changes.</p>

<p>•If -MD is used, the manifest entries will include system header files as well, thus slowing down cache hits slightly, just as using -MD slows down make. This is also the case for MSVC with /showIncludes.</p>

<p>•If -MMD is used, the manifest entries will not include system header files, which means ccache will ignore changes in them.</p>
<p>The depend mode will be disabled if any of the following holds:</p>

<p>•<b>depend_mode</b> is false.</p>

<p>•The compiler is not generating dependencies using -MD or -MMD (for MSVC, /showIncludes is added automatically if not specified by the user).</p> <h2>HANDLING OF NEWLY CREATED SOURCE FILES</h2>
<p>If modification time (mtime) or status change time (ctime) of the source file or one of the include files is equal to (or newer than) the time that ccache was invoked, ccache disables caching completely. This is done as a safety measure to avoid a race condition (see below). In practice, this is only a problem when using file systems with very low timestamp granularity. You can set <b>sloppiness</b> to <b>include_file_ctime,include_file_mtime</b> to opt out of the safety measure.</p>
<p>For reference, the race condition mentioned above consists of these events:</p>

<p>1.A source code file is read by ccache and added to the input hash.</p>

<p>2.The source code file is modified.</p>

<p>3.The compiler is executed and reads the modified source code.</p>

<p>4.Ccache stores the compiler output in the cache associated with the incorrect key (based on the unmodified source code).</p> <h2>CACHE DEBUGGING</h2>
<p>To find out what information ccache actually is hashing, you can enable the debug mode via the configuration option <b>debug</b> or by setting CCACHE_DEBUG in the environment. This can be useful if you are investigating why you don’t get cache hits. Note that performance will be reduced slightly.</p>
<p>When the debug mode is enabled, ccache will create up to five additional files next to the object file:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b></b><b>Filename</b><b></b></td> <td style="vertical-align: top;"><b></b><b>Debug level</b><b></b></td> <td style="vertical-align: top;"><b></b><b>Description</b><b></b></td> </tr> <tr> <td style="vertical-align: top;">&lt;objectfile&gt;.&lt;timestamp&gt;.ccache-input-c</td> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Binary input hashed by both the direct mode and the preprocessor mode.</td> </tr> <tr> <td style="vertical-align: top;">&lt;objectfile&gt;.&lt;timestamp&gt;.ccache-input-d</td> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Binary input only hashed by the direct mode.</td> </tr> <tr> <td style="vertical-align: top;">&lt;objectfile&gt;.&lt;timestamp&gt;.ccache-input-p</td> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Binary input only hashed by the preprocessor mode.</td> </tr> <tr> <td style="vertical-align: top;">&lt;objectfile&gt;.&lt;timestamp&gt;.ccache-input-text</td> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Human-readable combined diffable text version of the three files above.</td> </tr> <tr> <td style="vertical-align: top;">&lt;objectfile&gt;.&lt;timestamp&gt;.ccache-log</td> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Log for this object file.</td> </tr>
</table>

<p>The timestamp format is &lt;year&gt;&lt;month&gt;&lt;day&gt;_&lt;hour&gt;&lt;minute&gt;&lt;second&gt;_&lt;microsecond&gt;.</p>
<p>If you only need the log file, set <b>debug_level</b> (environment variable CCACHE_DEBUGLEVEL) to 1.</p>
<p>If <b>debug_dir</b> (environment variable CCACHE_DEBUGDIR) is set, the files above will be written to that directory with full absolute paths instead of next to the object file.</p>
<p>In the direct mode, ccache uses the 160 bit BLAKE3 hash of the “ccache-input-c” + “ccache-input-d” data (where <b>+</b> means concatenation), while the “ccache-input-c” + “ccache-input-p” data is used in the preprocessor mode.</p>
<p>The “ccache-input-text” file is a combined text version of the three binary input files. It has three sections (“COMMON”, “DIRECT MODE” and “PREPROCESSOR MODE”), which is turn contain annotations that say what kind of data comes next.</p>
<p>To debug why you don’t get an expected cache hit for an object file, you can do something like this:</p>

<p>1.Enable debug (CCACHE_DEBUG).</p>

<p>2.Build.</p>

<p>3.Clean and build again.</p>

<p>4.Compare the &lt;objectfile&gt;.&lt;timestamp&gt;.ccache-input-text files for the two builds. This together with the &lt;objectfile&gt;.&lt;timestamp&gt;.ccache-log files should give you some clues about what is happening.</p> <h2>COMPILING IN DIFFERENT DIRECTORIES</h2>
<p>When compiling the same source code in different directories, ccache often can’t share cached results if absolute paths become part of the input hash. These paths appear in:</p>

<p>•preprocessed source code (when using -g for debug info or absolute paths in -I options)</p>

<p>•command-line arguments (absolute paths to source files or include directories)</p>

<p>•macro expansions (__FILE__ macros and preprocessor warnings)</p>
<p>To enable cache sharing across different build directories for debug builds (using -g), normalize debug paths e.g. with GCC option -fdebug-prefix-map=$PWD=. (map current directory to relative) or -fdebug-compilation-dir=. (set compilation directory). Alternatively, set <b>hash_dir</b> to false (disables directory hashing).</p>
<p>For builds with absolute paths, set <b>base_dir</b> to a common parent directory. Ccache will convert absolute paths under this directory to relative paths before hashing.</p>
<p>For example, if projects are in /home/user/projects, set <b>base_dir</b> to /home/user/projects or just /home/user.</p> <h2>PRECOMPILED HEADERS</h2>
<p>Ccache has limited support for precompiled headers (PCH) with GCC and Clang.</p>
<p>Required configuration:</p>

<p>1.Set <b>sloppiness</b> to pch_defines,time_macros</p>
<p>•This is needed because ccache can’t detect time macro usage or #define changes when using PCH.</p>

<p>•Consider adding include_file_mtime,include_file_ctime for newly created files (see <i>HANDLING OF NEWLY CREATED SOURCE FILES</i>).</p> 
<p>2.One of:</p>
<p>•<b>GCC/Clang</b>: Use -include header (don’t use #include in source; the filename must be sufficient to find the header).</p>

<p>•<b>Clang only</b>: Use -include-pch with the generated PCH file.</p>

<p>•<b>GCC only</b>: Add -fpch-preprocess when compiling.</p> 
<p>3.For Clang, add -fno-pch-timestamp to disable timestamp checks.</p>
<p>Troubleshooting:</p>

<p>•Without proper setup, ccache falls back to the non-precompiled header (if available).</p>

<p>•If no fallback exists, you’ll see “Preprocessing failed” in statistics.</p>

<p>•Files using #pragma once instead of include guards may cause issues.</p> <h2>C++ MODULES</h2>
<p>Ccache does currently not support standard C++20 modules.</p>
<p>There is however limited support for “Clang modules” (the -fmodules option) with these requirements:</p>

<p>•Set <b>sloppiness</b> to modules.</p>

<p>•Enable both <b>direct mode</b> and <b>depend</b> <b>mode</b>.</p>
<p>This is how it works:</p>

<p>•Ccache hashes module.modulemap files but ignores Clang’s binary module cache.</p>

<p>•This works because identical module.modulemap files should produce compatible cached results.</p>

<p><br/>
<b>Note</b></p><p>The preprocessor mode doesn’t provide enough information for module <br/> support <b>depend mode</b>. When using the preprocessor mode Clang does not provide enough information to allow hashing of module.modulemap files.</p>
 <h2>SHARING A LOCAL CACHE</h2>
<p>A group of developers can increase the cache hit rate by sharing a local cache directory. To share a local cache without unpleasant side effects, the following conditions should to be met:</p>

<p>•Use the same cache directory.</p>

<p>•Make sure that the configuration option <b>hard_link</b> is false (which is the default).</p>

<p>•Make sure that all users are in the same group.</p>

<p>•Set the configuration option <b>umask</b> to <b>002</b>. This ensures that cached files are accessible to everyone in the group.</p>

<p>•Make sure that all users have write permission in the entire cache directory (and that you trust all users of the shared cache).</p>

<p>•Make sure that the setgid bit is set on all directories in the cache. This tells the filesystem to inherit group ownership for new directories. The following command might be useful for this:</p> <pre>find $CCACHE_DIR -type d | xargs chmod g+s</pre> <p>The reason to avoid the hard link mode is that the hard links cause unwanted side effects, as all links to a cached file share the file’s modification timestamp. This results in false dependencies to be triggered by timestamp-based build systems whenever another user links to an existing file. Typically, users will see that their libraries and binaries are relinked without reason.</p>
<p>You may also want to make sure that a base directory is set appropriately, as discussed in a previous section.</p> <h2>SHARING A CACHE ON NFS</h2>
<p>It is possible to put the cache directory on an NFS filesystem (or similar filesystems), but keep in mind that:</p>

<p>•Having the cache on NFS may slow down compilation. Make sure to do some benchmarking to see if it’s worth it.</p>

<p>•Ccache hasn’t been tested very thoroughly on NFS.</p>
<p>A tip is to set <b>temporary_dir</b> to a directory on the local host to avoid NFS traffic for temporary files.</p>
<p>It is recommended to use the same operating system version when using a shared cache. If operating system versions are different then system include files will likely be different and there will be few or no cache hits between the systems. One way of improving cache hit rate in that case is to set <b>sloppiness</b> to <b>system_headers</b> to ignore system headers.</p>
<p>An alternative to putting the main cache directory on NFS is to set up a remote storage file cache.</p> <h2>USING CCACHE WITH OTHER COMPILER WRAPPERS</h2>
<p>The recommended way of combining ccache with another compiler wrapper (such as “distcc”) is by letting ccache execute the compiler wrapper. This is accomplished by defining <b>prefix_command</b>, for example by setting the environment variable CCACHE_PREFIX to the name of the wrapper (e.g. distcc). Ccache will then prefix the command line with the specified command when running the compiler. To specify several prefix commands, set <b>prefix_command</b> to a space-separated list of commands.</p>
<p>Unless you set <b>compiler_check</b> to a suitable command (see the description of that configuration option), it is not recommended to use the form ccache anotherwrapper compiler args as the compilation command. It’s also not recommended to use the masquerading technique for the other compiler wrapper. The reason is that by default, ccache will in both cases hash the mtime and size of the other wrapper instead of the real compiler, which means that:</p>

<p>•Compiler upgrades will not be detected properly.</p>

<p>•The cached results will not be shared between compilations with and without the other wrapper.</p>
<p>Another minor thing is that if <b>prefix_command</b> is used, ccache will not invoke the other wrapper when running the preprocessor, which increases performance. You can use <b>prefix_command_cpp</b> if you also want to invoke the other wrapper when doing preprocessing (normally by adding -E).</p> <h2>CAVEATS</h2>
<p>•The direct mode fails to pick up new header files in some rare scenarios. See <i>The direct mode</i> above.</p> <h2>TROUBLESHOOTING</h2> <h3>General</h3>
<p>To understand what ccache is doing you can enable debug logging by setting <b>debug</b> to true or using the environment variable CCACHE_DEBUG=1. See <i>CACHE DEBUGGING</i> for details.</p>
<p>You can also use ccache -s to view cache hit rates, miss reasons and other performance metrics.</p> <h3>Performance</h3>
<p>Ccache is designed to work well with minimal configuration, but you can optimize performance further:</p>

<p>•Place the cache directory on fast storage (SSD preferred).</p>

<p>•Ensure sufficient RAM so cached files stay in the filesystem cache.</p>

<p>•Consider using remote storage for sharing the cache.</p>
<p>To monitor cache effectiveness, compare ccache -s output before and after builds to identify issues.</p>
<p>If “preprocessed cache hits” increases instead of “direct cache hits”, ccache is falling back to the slower preprocessor mode. Causes include:</p>

<p>•source code changes that don’t affect preprocessor output</p>

<p>•changes to include-related options (-I, -include, -D) that don’t change the actual preprocessed code</p>

<p>•using unsupported preprocessor options like -Xpreprocessor or -Wp,* (except -Wp,-MD,&lt;path&gt;, -Wp,-MMD,&lt;path&gt;, -Wp,-D&lt;define&gt;)</p>

<p>•first compilation after changing <b>base_dir</b></p>

<p>•include files with timestamps newer than ccache startup (see <i>HANDLING OF NEWLY CREATED SOURCE FILES</i>)</p>

<p>•code containing __TIME__, __DATE__, or __TIMESTAMP__ forces preprocessor mode (if these macros aren’t actually used or you don’t need current values, set <b>sloppiness</b> to time_macros)</p>

<p>•input file path changes (affects __FILE__ macro expansion)</p>
<p>If identical code doesn’t produce cache hits these are some possible causes:</p>

<p>•time/date macros or generated code with timestamps/build counters</p>

<p>•cache cleanup due to size limits</p>

<p>•environment differences affecting compilation</p>
<p>Common error counters:</p>

<p>•“Multiple source files”: The compiler was called with multiple source files at once (not supported by ccache).</p>

<p>•“Unsupported compiler option”: Enable debug logging to see which option was rejected.</p>

<p>•“Preprocessing failed”: Could indicate precompiled header issues (see <i>PRECOMPILED HEADERS</i>).</p>

<p>•“Could not use precompiled header”: See <i>PRECOMPILED HEADERS</i> for setup requirements.</p>

<p>•“Could not use modules”: See <i>C++ MODULES</i> for configuration needs and check which compiler option was rejected.</p> <h3>Corrupt object files</h3>
<p>It should be noted that ccache is susceptible to general storage problems. If a bad object file sneaks into the cache for some reason, it will of course stay bad. Some possible reasons for erroneous object files are bad hardware (disk drive, disk controller, memory, etc), buggy drivers or file systems, a bad <b>prefix_command</b> or compiler wrapper. If this happens, the easiest way of fixing it is this:</p>

<p>1.Build so that the bad object file ends up in the build tree.</p>

<p>2.Remove the bad object file from the build tree.</p>

<p>3.Rebuild with CCACHE_RECACHE set.</p>
<p>An alternative is to clear the whole cache with ccache -C if you don’t mind losing other cached results.</p>
<p>There are no reported issues about ccache producing broken object files reproducibly. That doesn’t mean it can’t happen, so if you find a repeatable case, please report it.</p> <h2>MORE INFORMATION</h2>
<p>Credits, mailing list information, bug reporting instructions, source code, etc, can be found on ccache’s web site: <i></i> &lt;https://ccache.dev&gt;.</p> <h2>AUTHOR</h2>
<p>Ccache was originally written by Andrew Tridgell and is currently developed and maintained by Joel Rosdahl. See AUTHORS.txt or AUTHORS.html and <i></i> &lt;https://ccache.dev/credits.html&gt; for a list of contributors.</p>
