---
title: "icmodmap(1)"
name: "icmodmap"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icmodmap/"
description: "icmodmap – Initializes the maintenance of C++ projects using modules"
---

<p>icmodmap – Initializes the maintenance of C++ projects using modules</p> <h2>SYNOPSIS</h2>
<pre><code>icmodmap [Options] [arg]</code></pre><h2>DESCRIPTION</h2>
<p>Although modules have already been available for quite some time, the Gnu <i>g++</i> compiler still shows a number of bugs related to C++ modules (cf. <i>https://gcc.gnu.org/bugzilla/show_bug.cgi?id=103524</i>). It’s possible that you stumble across some of these (or new) bugs when using modules. The number of reported bugs is gradually reducing, and the current state of affairs at least allows you to gain some experience in using modules.</p>
<p>Modules cannot mutually import each other. Consequently there’s always a linear, non-circular module hierarchy, which should be acknowledged when compiling files defining and using modules. <b>Icmodmap</b> determines this order and prepares the construction of programs using modules. Once <b>icmodmap</b> has done its job your favorite build-utility can be used as before. Just make sure that compilation uses the same <b>C++</b> standard as used by <b>icmodmap</b>, and provide the <i>-fmodules-ts</i> compiler option when compiling source files.</p>
<p><b>Icmodmap</b> assumes that modules are defined in separate sub-directories. For your own documentation it’s advised that filenames containing module (and partition) interface units start with <i>mod</i> (e.g., <i>modsupport.cc</i>. If a program defines two modules <i>First</i> and <i>Second</i> (e.g., in sub-directories <i>first</i> and <i>second</i> and <i>second/modsecond.cc</i> imports module <i>First</i> then <i>first/modfirst.cc</i> must be compiled before compiling <i>second/modsecond.cc</i>. This requirement is handled by <b>icmodmap</b>. Once the source files containing module interface units have been compiled the program’s remaining source files can be compiled as usual.</p>
<p>By default <b>icmodmap</b> expect projects using modules to be organized this way:</p>
<dl> 
<dt>o</dt> 
<dd>The project’s top-level directory contains a file <i>CLASSES</i>, where each line (ignoring (<b>C++</b>) comment) specifies the name of a sub-directory implementing one of the project’s components. Each sub-directory can (but does not have to) define a module, a module partition, a class (not part of a module, but maybe using modules), or other (source) files, maybe using modules;</dd> 
<dt>o</dt> 
<dd>If the project defines a program, the project’s top-level directory contains source files (like <i>main.cc</i>) defining the <i>main</i> function. <b>Icmodmap</b> also recognizes module interface units defined in the top-level directory (but, for clarity, module interface units should probably be defined in their own sub-directories).</dd> 
<dt>o</dt> 
<dd>Since partitions define sub-components of modules, consider defining partitions in sub-directories of their module asub-directories. When adopting this organization then these sub-sub-directories are specified in the <i>CLASSES</i> file. E.g., <pre>    module
    module/part1
    module/part2
 </pre> </dd> 
<dt>o</dt> 
<dd>Modules and partitions may define classes (preferably one class per module, one class per partition). If so the member functions of those classes can be defined in the module or partition’s directory.  </dd>
</dl>
<p><b>Icmodmap</b> inspects each directory specified in the <i>CLASSES</i> file, including the top-level directory. It recognizes interface units and source files implementing module components. It ignores comment, but the individual parts of specifications can be separated by spaces or tabs but not by comment. E.g., <i>export /* */ module Support;</i> is not recognized.</p>
<p>When compiling source files containing interface units the compiler is called using at least the following options (see also the options <i>--colors,</i> <i>--extension</i> and <i>--subdir</i> in section <b>Options</b>):</p>
<pre>    /bin/g++ ${ICMAKE_CPPSTD} -fmodules-ts -c -Wall</pre><p>If the environment variable ttICMAKE_CPP) standard is not defined then the <b>C++</b> standard used by default by the compiler is used. To define it use e.g., <i>export ICMAKE_CPPSTD=--std=c++26</i>.</p><h2>The program’s argument</h2>
<p>The program’s argument can be omitted or it can be specified in various ways:</p>
<dl> 
<dt>o</dt> 
<dd>when not specified <b>icmodmap</b> starts its mapping process, according to its default or explicitly specified options. E.g, when merely calling <b>icmodmap</b> it locates the project’s source files containing interface units, determines their compilation order, and compiles those files in the determined order;</dd> 
<dt>o</dt> 
<dd>when specified as <i>clean</i> the project’s <i>gcm.cache</i> sub-directory and the <i>gcm.cache</i> soft-links are removed. Compiled object files (e.g., files under <i>tmp/o</i> are not removed; removing those files is left to the used build-utility);</dd> 
<dt>o</dt> 
<dd>when specified as - interface unit files are not compiled but their source file names are written in the required compilation order to the standard output stream</dd> 
<dt>o</dt> 
<dd>otherwise <b>icmodmap</b>’s argument is a filename to receive the names of the source files that would have been written to the standard output stream when argument - would have been specified.  </dd>
</dl> <h2>OPTIONS</h2>
<p><i>Icmodmap</i> supports the following options:</p>
<dl> 
<dt>o</dt> 
<dd><b>--colors</b> (<b>-c</b>) <br/> by default the compiler is called using the option <i>-fdiagnostics-color=never</i>. When this option is specified the compiler messages may use colors;</dd> 
<dt>o</dt> 
<dd><b>--dependencies</b> (<b>-d</b>) <br/> the dependencies between modules is shown using this option. Module defining source files are not compiled. <b>Icmodmap’s</b> output may look like this: <pre>    Dependencies:
       LOCAL module Square
       LOCAL module DepSquare
           imports LOCAL module Square
 </pre> indicating that modules <i>Square</i> and <i>DepSquare</i> are defined by the current project, and the module <i>DepSquare</i> depends on the module <i>Square</i>.</dd> 
 
<dd>It’s also possible that modules depend on modules defined by other projects. In that case the output may look like this: <pre>    Dependencies:
       LOCAL module Square
           imports EXTERN module RectAngle
       LOCAL module DepSquare
           imports LOCAL module Square
       EXTERN module RectAngle
 </pre> In this example module <i>RectAngle</i> is a module made available by some other project. The local modue <i>DepSquare</i>, as before, depends on <i>Square</i>. In this example the <i>RectAngle.gcm</i> file must be available in the project’s <i>gcm.cache</i> directory before module <i>Square</i> can be compiled (it’s normally made available via a soft-link to the actual file);</dd> 
<dt>o</dt> 
<dd><b>--extension</b>=<i>ext</i> (<b>-x</b>) <br/> <i>ext</i> is the extension of the source files inspected by <b>icmodmap</b>. By default it is <i>.cc</i>;</dd> 
<dt>o</dt> 
<dd><b>--extern</b>=<i>arg</i> (<b>-e</b>) <br/> when modules depend on externally available modules then the locations of the directories containing those <i>.gcm</i> files can be specified using this option. If those external <i>.gcm</i> files are all located in a single directory then the location of the that directory (absolute or relative to the current project’s top-level directory) can be specified by <i>arg</i>.</dd> 
 
<dd>If those external <i>.gcm</i> files are located in multiple directories then the locations of those directories are specified in a file which is specified by <i>arg</i>. In this case each of <i>arg’s</i> lines specifies the location of an external directory, ignoring empty lines and lines starting with <i>//</i>;</dd> 
<dt>o</dt> 
<dd><b>--help</b> (<b>-h</b>) <br/> Provides usage info, returning 0 to the operating system;</dd> 
<dt>o</dt> 
<dd><b>--ignore</b>=<i>list</i> (<b>-i</b>) <br/> use this option instead of using the <i>CLASSES</i> file. When using this option all (one-level deep) sub-directories (and the project’s top-level directory) are inspected except for those listed in the <i>list</i> argument. If <i>list</i> must specify multiple directories then surround the space-separated sub-directory names by quotes. To visit all sub-directories use <i>’’</i>;</dd> 
<dt>o</dt> 
<dd><b>--library</b>=<i>lib</i> (<b>-l</b>) <br/> <i>lib</i> specifies the path (relative to the project’s top-level directory) of a (library) file containing the project’s .o files. To determine whether source files defining interface units must be (re)compiled their timestamps are not only compared to the timestamps of their object files but also to the timestamp of the library;</dd> 
<dt>o</dt> 
<dd><b>--mark</b>=<i>arg</i> (<b>-m</b>) <br/> <i>arg</i> can be +, ++, or a filename. When this option is used interface units depending on other modified interface units are also compiled.</dd> 
 
<dd>If <i>arg</i> is ++ then the last write times of <i>all</i> files implementing or using those interface units are set to the current time.</dd> 
 
<dd>If <i>arg</i> is neither + nor ++ then <i>arg</i> is the name of a file it receiving the names of the files otherwise processed by ’++’;</dd> 
<dt>o</dt> 
<dd><b>--quiet</b>=<i>what</i> (<b>-q</b>) <br/> by default the compiler calls and the dependencies are written to the std. output stream. Specify ’what’ as: <br/> c - to suppress showing the compiler commands; <br/> d - to suppress showing the dependencies; <br/> any other argument: both ’c’ and ’d’. <br/> <i>--verbose</i> suppresses --quiet;</dd> 
<dt>o</dt> 
<dd><b>--subdir</b> (<b>-s</b>) <br/> By default the project’s <i>tmp/o</i> sub-directory receives the compiled interface unit files, using their <i>CLASSES’</i> compilation order number prefix (e.g., <i>tmp/o/1modsquare.o, tmp/o/2modepquare.o,</i> <i>...</i>). When this options is specified the compiled files are located in the same sub-directory as their source files (in which case an order number prefix is not used);</dd> 
<dt>o</dt> 
<dd><b>--version</b> (<b>-v</b>) <br/> Displays <b>icmodmap</b>’s version.</dd> 
<dt>o</dt> 
<dd><b>--verbose</b> (<b>-V</b>) <br/> Shows additional output when determining the module compilation order and compiling the module definition files.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The following program defines a module <i>Square</i> in its sub-directory <i>square</i>, containing this <i>modsquare.cc</i> file:</p>

<pre>export module Square;
export
{
    double square(double value);
    class Square
    {
        double d_amount;
        public:
            Square(double amount = 0);          // initialize
            void amount(double value);          // change d_amount
            double amount() const;              // return d_amount
            double lastSquared() const;         // returns g_squared
            double square() const;              // returns sqr(d_amount)
    };
}
double g_squared;
</pre>

<p>The <i>main</i> function imports the <i>Square</i> module and uses its facilities. It also imports the <i>iostream</i> module-compiled system header. That header is not inspected by <b>icmodmap</b>, and must be available before the <i>main.cc</i> file can be compiled. Here is the <i>main.cc</i> source file:</p>

<pre>import Square;
import &lt;iostream&gt;;
int main(int argc, char **argv)
{
    std::cout &lt;&lt; &quot;the square of &quot; &lt;&lt; argc &lt;&lt; &quot; is &quot; 
                                        &lt;&lt; square(argc) &lt;&lt; ’\n’;
    Square obj{12};
    std::cout &lt;&lt; &quot;the square of 12 is &quot; &lt;&lt; obj.square() &lt;&lt; &quot;\n&quot;
                &quot;the last computed square is &quot; &lt;&lt; 
                obj.lastSquared() &lt;&lt; ’\n’;
}
</pre>

<p>Executing <i>icmodmap -d</i> shows <i>Square</i> as a local module:</p>
<pre>    Dependencies:
       LOCAL module Square
 </pre>

<p>Executing <i>icmodmap -V</i> performs and shows the compilation of <i>square/module.cc</i> as well as the names of the source files implementing (declaring) its components or merely importing the module:</p>
<pre>    Defining a soft-link from gcm.cache/usr -&gt; /usr
    Inspecting square/
       scanning square1.cc
           declares module Square
       scanning amount1.cc
           declares module Square
       scanning square.cc
           declares module Square
       scanning square2.cc
           declares module Square
       scanning modsquare.cc
           defines module Square
       scanning amount2.cc
           declares module Square
       scanning lastsquared.cc
           declares module Square
    Inspecting ./
       scanning main.cc
           imports module Square
    Compiling...
       in square: /bin/g++ --std=c++26 -fdiagnostics-color=never  -c
            -fmodules-ts -Wall -o ../tmp/o/1modsquare.o modsquare.cc 
 </pre>
 <h2>SEE ALSO</h2>
<p><b>icmake</b>(1).</p> <h2>BUGS</h2>
<p>None reported.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
