---
title: "File::Map(3)"
name: "file-map"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-map/"
description: "File::Map – Memory mapping made simple and safe."
---

<p>File::Map – Memory mapping made simple and safe.</p> <h2>VERSION</h2>
<p>version 0.71</p> <h2>SYNOPSIS</h2>
<pre><code> use File::Map 'map_file';
 
 map_file my $map, $filename, '+&lt;';
 $map =~ s/bar/quz/g;
 substr $map, 1024, 11, "Hello world";</code></pre><h2>DESCRIPTION</h2>
<p>File::Map maps files or anonymous memory into perl variables.</p> <h3>Advantages of memory mapping</h3>
<ul> <li>Unlike normal perl variables, mapped memory is (usually) shared between threads or forked processes.</li> <li>It is an efficient way to slurp an entire file. Unlike for example File::Slurp, this module returns almost immediately, loading the pages lazily on access. This means you only 'pay' for the parts of the file you actually use.</li> <li>Perl usually doesn't return memory to the system while running, mapped memory can be returned.</li>
</ul> <h3>Advantages of this module over other similar modules</h3>
<ul> <li>Safety and Speed <p>This module is safe yet fast. Alternatives are either fast but can cause segfaults or lose the mapping when not used correctly, or are safe but rather slow. File::Map is as fast as a normal string yet safe.</p> </li> <li>Simplicity <p>It offers a simple interface targeted at common usage patterns</p> </li>
</ul> <ul> <li>Files are mapped into a variable that can be read just like any other variable, and it can be written to using standard Perl techniques such as regexps and &quot;substr&quot;.</li> <li>Files can be mapped using a set of simple functions. There is no need to know weird constants or the order of 6 arguments.</li> <li>It will automatically unmap the file when the scalar gets destroyed. This works correctly even in multi-threaded programs.</li>
</ul> 
<ul> <li>Portability <p>File::Map supports Unix and Windows.</p> </li> <li>Thread synchronization <p>It has built-in support for thread synchronization.</p> </li>
</ul> <h2>FUNCTIONS</h2> <h3>Mapping</h3>
<p>The following functions for mapping a variable are available for exportation. Note that all of these functions throw exceptions on errors, unless noted otherwise.</p>
<p><i>map_handle </i><i>$lvalue</i><i>, </i><i>$filehandle</i><i>, </i><i>$mode</i><i> = '&lt;', </i><i>$offset</i><i> = 0, </i><i>$length</i><i> = -s(*handle) - </i><i>$offset</i></p>
<p>Use a filehandle to map into an lvalue. $filehandle should be a scalar filehandle. $mode uses the same format as &quot;open&quot; does (it currently accepts &quot;&lt;&quot;, &quot;+&lt;&quot;, &quot;&gt;&quot; and &quot;+&gt;&quot;). $offset and $length are byte positions in the file, and default to mapping the whole file.</p>
<p><i>* map_file </i><i>$lvalue</i><i>, </i><i>$filename</i><i>, </i><i>$mode</i><i> = '&lt;', </i><i>$offset</i><i> = 0, </i><i>$length</i><i> = -s($filename) - </i><i>$offset</i></p>
<p>Open a file and map it into an lvalue. Other than $filename, all arguments work as in map_handle.</p>
<p><i>* map_anonymous </i><i>$lvalue</i><i>, </i><i>$length</i><i>, </i><i>$type</i></p>
<p>Map an anonymous piece of memory. $type can be either 'shared', in which case it will be shared with child processes, or 'private', which won't be shared.</p>
<p><i>* sys_map </i><i>$lvalue</i><i>, </i><i>$length</i><i>, </i><i>$protection</i><i>, </i><i>$flags</i><i>, </i><i>$filehandle</i><i>, </i><i>$offset</i><i> = 0</i></p>
<p>Low level map operation. It accepts the same constants as mmap does (except its first argument obviously). If you don't know how mmap works you probably shouldn't be using this.</p>
<p><i>* unmap </i><i>$lvalue</i></p>
<p>Unmap a variable. Note that normally this is not necessary as variables are unmapped automatically at destruction, but it is included for completeness.</p>
<p><i>* remap </i><i>$lvalue</i><i>, </i><i>$new_size</i></p>
<p>Try to remap $lvalue to a new size. This call is linux specific and not supported on other systems. For a file backed mapping a file must be long enough to hold the new size, otherwise you can expect bus faults. For an anonymous map it must be private, shared maps can not be remapped. <b>Use with caution</b>.</p> <h3>Auxiliary</h3>
<p><i>* sync </i><i>$lvalue</i><i>, </i><i>$synchronous</i><i> = 1</i></p>
<p>Flush changes made to the memory map back to disk. Mappings are always flushed when unmapped, so this is usually not necessary. If $synchronous is true and your operating system supports it, the flushing will be done synchronously.</p>
<p><i>* pin </i><i>$lvalue</i></p>
<p>Disable paging for this map, thus locking it in physical memory. Depending on your operating system there may be limits on pinning.</p>
<p><i>* unpin </i><i>$lvalue</i></p>
<p>Unlock the map from physical memory.</p>
<p><i>* advise </i><i>$lvalue</i><i>, </i><i>$advice</i></p>
<p>Advise a certain memory usage pattern. This is not implemented on all operating systems, and may be a no-op. The following values for $advice are always accepted:.</p>
<ul> <li>normal <p>Specifies that the application has no advice to give on its behavior with respect to the mapped variable. It is the default characteristic if no advice is given.</p> </li> <li>random <p>Specifies that the application expects to access the mapped variable in a random order.</p> </li> <li>sequential <p>Specifies that the application expects to access the mapped variable sequentially from start to end.</p> </li> <li>willneed <p>Specifies that the application expects to access the mapped variable in the near future.</p> </li> <li>dontneed <p>Specifies that the application expects that it will not access the mapped variable in the near future.</p> </li>
</ul>
<p>On some systems there may be more values available, but this can not be relied on. Unknown values for $advice will cause a warning but are further ignored.</p>
<p><i>* protect </i><i>$lvalue</i><i>, </i><i>$mode</i></p>
<p>Change the memory protection of the mapping. $mode takes the same format as &quot;open&quot;, but also accepts sys_map style constants.</p> <h3>Locking</h3>
<p>These locking functions provide locking for threads for the mapped region. The mapped region has an internal lock and condition variable. The condition variable functions(&quot;wait_until&quot;, &quot;notify&quot;, &quot;broadcast&quot;) can only be used inside a locked block. If your perl has been compiled without thread support the condition functions will not be available.</p>
<p><i>* lock_map </i><i>$lvalue</i></p>
<p>Lock $lvalue until the end of the scope. If your perl does not support threads, this will be a no-op.</p>
<p><i>* wait_until { block } </i><i>$lvalue</i></p>
<p>Wait for block to become true. After every failed attempt, wait for a signal. It returns the value returned by the block.</p>
<p><i>* notify </i><i>$lvalue</i></p>
<p>This will signal to one listener that the map is available.</p>
<p><i>* broadcast </i><i>$lvalue</i></p>
<p>This will signal to all listeners that the map is available.</p> <h3>Constants</h3>
<dl> 
<dt>PROT_NONE, PROT_READ, PROT_WRITE, PROT_EXEC, MAP_ANONYMOUS, MAP_SHARED, MAP_PRIVATE, MAP_ANON, MAP_FILE</dt> 
<dd>These constants are used for sys_map. If you think you need them your mmap manpage will explain them, but in most cases you can skip sys_map altogether.</dd>
</dl> <h2>EXPORTS</h2>
<p>All previously mentioned functions are available for exportation, but none are exported by default. Some functions may not be available on your OS or your version of perl as specified above. A number of tags are defined to make importation easier.</p>
<ul> <li>:map <p>map_handle, map_file, map_anonymous, sys_map, unmap</p> </li> <li>:extra <p>remap, sync, pin, unpin, advise, protect</p> </li> <li>:lock <p>lock_map, wait_until, notify, broadcast</p> </li> <li>:constants <p>PROT_NONE, PROT_READ, PROT_WRITE, PROT_EXEC, MAP_ANONYMOUS, MAP_SHARED, MAP_PRIVATE, MAP_ANON, MAP_FILE</p> </li> <li>:all <p>All functions defined in this module.</p> </li>
</ul> <h2>DIAGNOSTICS</h2> <h3>Exceptions</h3>
<ul> <li>Could not &lt;function name&gt;: this variable is not memory mapped <p>An attempt was made to &quot;sync&quot;, &quot;remap&quot;, &quot;unmap&quot;, &quot;pin&quot;, &quot;unpin&quot;, &quot;advise&quot; or &quot;lock_map&quot; an unmapped variable.</p> </li> <li>Could not &lt;function name&gt;: &lt;system error&gt; <p>Your OS didn't allow File::Map to do what you asked it to do for some reason.</p> </li> <li>Trying to &lt;function_name&gt; on an unlocked map <p>You tried to &quot;wait_until&quot;, &quot;notify&quot; or &quot;broadcast&quot; on an unlocked variable.</p> </li> <li>Zero length not allowed for anonymous map <p>A zero length anonymous map is not possible (or in any way useful).</p> </li> <li>Can't remap a shared mapping <p>An attempt was made to remap a mapping that is shared among different threads, this is not possible.</p> </li> <li>Window (&lt;start&gt;, &lt;end&gt;) is outside the file <p>The offset and/or length you specified were invalid for this file.</p> </li> <li>Can't map fake filehandle <p>The filehandle you provided is not real. This may mean it's a scalar string handle or a tied handle.</p> </li> <li>No such flag &lt;flag_name&gt; <p>The flag given for map_anonymous isn't valid, it should either be &quot;shared&quot; or &quot;private&quot;.</p> </li>
</ul> <h3>Warnings</h3>
<ul> <li>Writing directly to a memory mapped file is not recommended <p>Due to the way perl works internally, it's not possible to write a mapping implementation that allows direct assignment yet performs well. As a compromise, File::Map is capable of fixing up the mess if you do it nonetheless, but it will warn you that you're doing something you shouldn't. This warning is only given when &quot;use warnings 'substr'&quot; is in effect.</p> </li> <li>Truncating new value to size of the memory map <p>This warning is additional to the previous one, warning you that you're losing data. This warning is only given when &quot;use warnings 'substr'&quot; is in effect.</p> </li> <li>Shouldn't mmap non-binary filehandle <p>You tried to to map a filehandle that has some encoding layer. Encoding layers are not supported by File::Map. This warning is only given when &quot;use warnings 'layer'&quot; is in effect. Note that this may become an exception in a future version.</p> </li> <li>Unknown advice '&lt;advice&gt;' <p>You gave advise an advice it didn't know. This is either a typo or a portability issue. This warning is only given when &quot;use warnings 'portable'&quot; is in effect.</p> </li> <li>Syncing a readonly map makes no sense <p>&quot;sync&quot; flushes changes to the map to the filesystem. This obviously is of little use when you can't change the map. This warning is only given when &quot;use warnings 'io'&quot; is in effect.</p> </li> <li>Can't overwrite an empty map <p>Overwriting an empty map is rather nonsensical, hence a warning is given when this is tried. This warning is only given when &quot;use warnings 'substr'&quot; is in effect.</p> </li>
</ul> <h2>DEPENDENCIES</h2>
<p>This module depends on perl 5.8 and Sub::Exporter::Progressive. Perl 5.8.8 or higher is recommended because older versions can give spurious warnings.</p>
<p>In perl versions before 5.11.5 many string functions including &quot;substr&quot; are limited to 32bit logic &lt;http://rt.perl.org/rt3//Public/Bug/Display.html?id=72784&gt;, even on 64bit architectures. Effectively this means you can't use them on strings bigger than 2GB. If you are working with such large files, it is strongly recommended to upgrade to 5.12.</p>
<p>In perl versions before 5.17.5, there is an off-by-one bug in Perl's regexp engine, as explained here &lt;http://rt.perl.org/rt3//Public/Bug/Display.html?id=73542&gt;. If the length of the file is an exact multiple of the page size, some regexps can trigger a segmentation fault.</p> <h2>PITFALLS</h2>
<ul> <li>This module doesn't do any encoding or newline transformation for you, and will reject any filehandle with such features enabled as mapping it would return a different value than reading it normally. Most importantly this means that on Windows you have to remember to use the &quot;:raw&quot; open mode or binmode to make your filehandles binary before mapping them, as by default it would do &quot;crlf&quot; transformation. See PerlIO for more information on how that works.</li> <li>You can map a &quot;:utf8&quot; filehandle, but writing to it may be tricky. Hic sunt dracones.</li> <li>You probably don't want to use &quot;&gt;&quot; as a mode. This does not give you reading permissions on many architectures, resulting in segmentation faults when trying to read a variable (confusingly, it will work on some others like x86).</li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>As any piece of software, bugs are likely to exist here. Bug reports are welcome.</p>
<p>Please report any bugs or feature requests to &quot;bug-file-map at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=File-Map&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Unicode file mappings are known to be buggy on perl 5.8.7 and lower.</p> <h2>SEE ALSO</h2>
<ul> <li>Sys::Mmap, the original Perl mmap module</li> <li><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), your mmap man page</li> <li>Win32::MMF</li> <li>CreateFileMapping at MSDN: &lt;http://msdn.microsoft.com/en-us/library/aa366537(VS.85).aspx&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
