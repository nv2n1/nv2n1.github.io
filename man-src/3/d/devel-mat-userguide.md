---
title: "Devel::MAT::UserGuide(3)"
name: "devel-mat-userguide"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-userguide/"
description: "\"Devel::MAT::UserGuide\" – a users' introduction to \"Devel::MAT\""
---

<p>&quot;Devel::MAT::UserGuide&quot; – a users' introduction to &quot;Devel::MAT&quot;</p> <h2>OVERVIEW</h2>
<p>The &quot;Devel::MAT&quot; ecosystem allows developers of <i>perl</i> programs to inspect and analyse memory-related problems such as memory leaks, unexpected memory consumption, or odd state. This is an &quot;offline&quot; analysis system, in the sense that the analysis tools all run in a different process, possibly at a later time, than the <i>perl</i> process that is being analysed.</p>
<p>The basic workflow consists of two main stages: first a <i>heap dump</i> file is generated from the <i>perl</i> process being debugged, at or around the time that the problem becomes apparent, and secondly this file is loaded by an analysis tool in order to inspect the contents.</p>
<p>These two stages are described here separately. It is important to note that they don't have to be done at the same time, on the same <i>perl</i> process, or even on the same sort of machine. It is fully possible to capture the heap from a process on, say, a small server, then copy the file to a development workstation or laptop and analyse it there at a later time. It is for this reason that the heap-dumping part, Devel::MAT::Dumper, is now separated into its own CPAN distribution. This means it can be installed on its own, without all the extra dependencies the full set of analysis tools require.</p> <h2>CAPTURING THE HEAP</h2>
<p>To generate the heap dump file that captures the contents of the heap, the Devel::MAT::Dumper module is used. Ultimately the &quot;dump&quot; function within it needs to be called, but usually one of the module load options can be used on the <i>perl</i> commandline to achieve this without requiring the running code to be modified.</p>
<p>For example, the &quot;-dump_at_DIE&quot; option means that a heap dump will be written just before the process quits due to an uncaught exception:</p>

<pre>  $ perl -MDevel::MAT::Dumper=-dump_at_DIE program.pl
</pre>
<p>At this point, the program will start up and run normally, but if it is about to die, it will first write a <i>.pmat</i> file capturing the contents of the memory.</p>

<pre>  ...
  Dumping to program.pl.pmat because of DIE
  Can't call method &quot;method&quot; on an undefined value at program.pl line 123.
</pre>
<p>There are a variety of other options for other situations, to suit other sorts of bugs and issues under investigation. For more options, see the documentation at &quot;IMPORT OPTIONS&quot; in Devel::MAT::Dumper.</p> <h2>ANALYSING THE HEAP</h2>
<p>Now that we have a <i>.pmat</i> file, we can load it and start to inspect the contents. A lot of the smaller, simpler tools are built as plugins for the main <i>pmat</i> command shell, so we can start by loading the heap file there.</p>

<pre>  $ pmat program.pl.pmat
  Perl memory dumpfile from perl 5.24.1
  Heap contains 15624 objects
  pmat&gt;
</pre>
<p>In this shell a collection of commands is available to help analyse and inspect the contents of memory represented by this heap dump, which can be used in an interactive way, trying to narrow down to find the cause of the memory issue.</p>
<p>It is hard in general to describe exactly what sequence of analysis commands will be best to find the problem, as the specifics of each individual case will call for different kinds of analysis and require us to ask different questions of the toolset.</p>
<p>Ultimately there is quite a variety of possible underlying causes of memory growth in a Perl program; a few possible causes could be:</p>
<ul> <li>A single large SV such as a hash or array containing millions of items, or a single string possibly gigabytes in length.</li> <li>A large number of SVs being created retained indefinitely, never being reclaimed.</li> <li>A large number of temporary SVs being created, but due to internal reference cycles their memory is never reclaimed despite them now being unreachable.</li>
</ul>
<p>This list of course is quite incomplete - there are as many different variations of erroenous memory usage as there are possible programs to write. Additionally, a lot of more interesting programs often suffer multiple overlapping issues at once. Nevertheless, this broad categorisation can help to describe some overall approaches to finding memory usage issues.</p>
<p>A good first step to take in the <i>pmat</i> shell to try to distinguish these cases is to use the &quot;largest&quot; command. This command requires no additional arguments, and by default will print (in size order), the five largest individual SVs in the entire heap.</p>

<pre>  pmat&gt; largest
</pre>
<p>For more information about the &quot;largest&quot; command, see also &quot;largest&quot; in Devel::MAT::Tool::Sizes.</p> <h3>One Large SV</h3>
<p>Sometimes you'll find a single SV that far outweighs all the others; for example:</p>

<pre>  pmat&gt; largest
  SCALAR(PV) at 0x6a47708: 1.6 GiB
  SCALAR(PV) at 0x1a59488: 4.0 MiB
  HASH(0) at 0xfb4770=strtab: 1.5 MiB
  SCALAR(PV) at 0x71b6468: 707.3 KiB
  SCALAR(PV) at 0x71be2f0: 609.6 KiB
  others: 46.2 MiB
</pre>
<p>In this output, we see that the topmost SV reported, at address 0x6a47708 is much larger than everything else put together. In this case we have essentially already found the cause of the memory usage growth, and we can proceed by identifying what this particular SV actually is, by following the process in Devel::MAT::UserGuide::IdentifyingAnSV.</p>
<p>For a brief overview, we can just count the total number of objects of various kinds in the heap:</p>

<pre>  pmat&gt; count
    Kind       Count (blessed)        Bytes (blessed)
    ARRAY        182         0     16.0 KiB          
    CODE         182         0     22.8 KiB          
    GLOB         325         0     48.2 KiB          
    ...
</pre>
<p>We can inspect the callstack at the time the heap dump was made:</p>

<pre>  pmat&gt; callers
  caller(0): CODE(PP) at 0x55555582a4e8=&amp;main::__ANON__ =&gt; void
    at t/test.pl line 49
    $_[0]: SCALAR(PV) at 0x55c2bdce2778 = &quot;arguments&quot;
    $_[1]: SCALAR(PV) at 0x55c2bdce2868 = &quot;go&quot;
    $_[2]: SCALAR(PV) at 0x55c2bdce26e8 = &quot;here&quot;
  ...
</pre> <h2>COMMAND HELP</h2>
<p>A list of the commands currently available in the shell can be found by the &quot;help&quot; command:</p>

<pre>  pmat&gt; help
  callers   - Display the caller stack
  count     - Count the various kinds of SV
  elems     - List the elements of an ARRAY SV
  ...
</pre>
<p>For more information about a particular command, give its name as an argument to the &quot;help&quot; command:</p>

<pre>  pmat&gt; help sizes
  sizes - Summarize object and byte counts across different SV types
  SYNOPSIS:
    sizes [OPTIONS...]
  OPTIONS:
    --owned     sum SVs by owned size
    --struct    sum SVs by structural size
</pre>
<p>Also note that each command is implemented by a (correctly-cased) package under the &quot;Devel::MAT::Tool&quot; namespace. For example, the &quot;count&quot; tool is implemented by, and therefore more documentation can be found in, the Devel::MAT::Tool::Count package.</p> <h3>Specifying SVs</h3>
<p>Many commands operate on a particular given SV. This can be specified in several ways:</p>
<ul> <li>A numerical address directly:  <pre>   pmat&gt; show 0x55a7e4e59f78
   IO()=IO::File at 0x55a7e4e59f78 with refcount 1
   ...
    </pre> </li> <li>A named root SV (see the &quot;roots&quot; command for a list of them all):  <pre>   pmat&gt; show defstash
   STASH(61) at 0x55a7e4d69060=defstash with refcount 2
    </pre> </li> <li>A named symbol from the symbol table. Note that subs require the &quot;&amp;&quot; sigil:  <pre>  pmat&gt; show $warnings::VERSION
  SCALAR(PV) at 0x55a7e4d96550 with refcount 1
  ...
  pmat&gt; show &amp;warnings::import
  CODE(PP) at 0x55a7e4dc3458 with refcount 1
  ...
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
