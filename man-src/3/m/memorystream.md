---
title: "memorystream(3)"
name: "memorystream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memorystream/"
description: "FBB::MemoryStream – I/O operations on memory segments"
---

<p>FBB::MemoryStream – I/O operations on memory segments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/memorystream&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>This class combines the features of the <b>std::istream</b> and <b>std::ostream</b> classes, operating on memory segments (cf. <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)).</p>
<p>As with <i>std::fstream</i> objects, <b>FBB::MemoryStream</b> objects do not keep separate offsets for reading and writing: the seek-members always refer to the (single) offset maintained by the <b>FBB::MemoryBridge</b> object to which the <b>MemoryStream</b> object (indirectly) interfaces.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::MemoryBuf</b> (private inheritance), <br/> <b>std::iostream</b>,</p>
 <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>MemoryStream()</b>: <br/> The default constructor defines a stub a <b>MemoryStream</b> object that cannot immediately be used to access memory segments. To use it, its member <i>open</i> must first be called.</dd> 
<dt>o</dt> 
<dd><b>MemoryStream(std::string const &amp;bufSize, [bool erase = false,]</b> <b>std::ios::openmode openMode = std::ios::in | std::ios::out,</b> <b>size_t access = 0600)</b>: <br/> Constructs a <b>MemoryStream</b> object inheriting the facilities of the <i>std::iostream</i> class. Its default capacity is specified by <i>bufSize</i> (cf. section <i>BUFSIZE</i>), using memory segment(s) containing the stream’s bytes.</dd> 
 
<dd>The access rights of the data stored in <b>MemoryStream</b> objects are defined by the <i>access</i> parameter, interpreted as an octal value, using the specifications used by (<b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1)).</dd> 
 
<dd>The <i>erase</i> parameter is used to specify what happens to the memory segments once the <b>MemoryStream</b> object goes out of scope. When omitted or specified as <i>false</i> the allocated memory segments are not erased from memory when the object goes out of scope (and can be reaccessed until the computer is rebooted) using the memory object’s <i>ID</i> (see the next constructor). When specified as <i>true</i> the memory segments are erased from memory when the object goes out of scope.</dd> 
 
<dd>If construction fails, an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>MemoryStream(int id, [bool erase = false,]</b> <b>std::ios::openmode openMode = std::ios::in | std::ios::out)</b>: <br/> Constructs a <b>MemoryStream</b> connecting to the memory segments created by the previous constructor, using the memory segment’s <i>ID</i> defined by that constructor.</dd> 
 
<dd>The <i>erase</i> parameter is used as it is used by the previous constructor.</dd> 
 
<dd>Specifying the <i>ios::trunc</i> flag (or a comparable flag, like merely <i>ios::out</i>) immediately clears the current content of the memory segments.</dd> 
 
<dd>An <i>FBB::Exception</i> is thrown if construction fails (e.g., no memory segment having ID <i>id</i> exists),  </dd>
</dl>
<p>The move/copy constructors and assignment operators are not available.</p> <h2>BUFSIZE</h2>
<p>The <i>bufSize</i> parameter required by the second <b>MemoryStream</b> constructor and the <i>open</i> member (see below) specifies the default number nummber of shared memory memory blocks and their sizes. The size of the memory blocks is specified as <i>k, M</i> or <i>G</i>, indicating block sizes in kilo-, Mega- and GigaBytes. Before those letters the default number of blocks is specified. E.g., <i>&quot;100M&quot;</i>. Internally the number of kiloBytes is converted to `pages’, using the system’s page size, which is commonly equal to 4 kB (so when specifying <i>&quot;5k&quot;</i> then the stream prepares for two shared data segments, each having a capacity of 4 kB. The number of MegaBytes is used as specified, and when specifying <i>GB</i> the data segments are .5 GB.</p>
<p>The number of shared data segments is aotomatically enlarged when the current capacity is exceeded, and the potentially available data segments are initially not allocated: they’re allocated once information is written into their areas.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <i>std::iostream</i> are available.</p>
<dl> 
<dt>o</dt> 
<dd><b>void exceptions(std::ios::iostate flag)</b>: <br/> After calling this member exceptions thrown while processing a <b>MemoryStream</b> leave the <b>MemoryStream</b> object, setting the stream’s state to <i>flag</i>. Such exceptions are caught as usual, while the object’s <i>iostate</i> is set to <i>flag</i>, allowing internally generated exceptions to be distinguished from other exceptions. Commonly the argument <i>std::ios::badbit</i> is used.</dd> 
<dt>o</dt> 
<dd><b>int id() const</b>: <br/> The ID of the memory segments is returned.</dd> 
<dt>o</dt> 
<dd><b>void info(std::ostream &amp;out)</b>: <br/> Information about the object’s <i>MemoryBuf</i> is inserted into <i>out</i>: the IDs of the memory data blocks, their sizes, the current maximum number of memory data blocks, the number of bytes that can be read from the memory segments, and its actual storage capacity.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize maxEnd() const</b>: <br/> When using a <b>MemoryStream</b> object the offset just beyond thecurrent maximum offset is returned. E.g., if a <b>MemoryStream</b> object is configured with 5 data blocks of 1 MB each, then <i>maxEnd</i> returns 5 * 1024 * 1024. When the object extends its number of data blocks <i>maxEnd</i> returns the corresponding new value.</dd> 
<dt>o</dt> 
<dd><b>void open(char const *bufSize, [bool erase = false,]</b> <b>std::ios::openmode openMode = std::ios::in | std::ios::out,</b> <b>size_t access = 0600)</b>: <br/> This member can be used to activate a <b>MemoryStream</b> object initially created by its default constructor. It expects the same argument as the second constructor. A matching <i>close</i> member does not exist and is not required.</dd> 
 
<dd>If opening fails, an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>void open(int id, [bool erase = false,]</b> <b>std::ios::openmode openMode = std::ios::in | std::ios::out,</b> <b>size_t access = 0600)</b>: <br/> This member can be used to activate a <b>MemoryStream</b> object initially created by its default constructor specifying the <i>ID</i> of a previously constructed <b>MemoryStream</b> object. It expects the same argument as the third constructor. A matching <i>close</i> member does not exist and is not required.</dd> 
 
<dd>If opening fails, an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>void setErase(bool erase)</b>: <br/> This member is used to change the <i>erase</i> setting of a <b>MemoryStream</b> object. It can be used by, e.g., forking programs where the program constructs a <b>MemoryStream</b> object specifying <i>erase == false</i>, but whose memory segments should be erased when the parent process ends but not also when the child process ends. This is accomplished by calling <i>setErase(true)</i> in the parent process.</dd> 
<dt>o</dt> 
<dd><b>void truncate(std::streamsize size)</b>: <br/> This member is used to reduce or enlarge the available memory size of a <b>MemoryStream</b> to <i>size</i>. If it’s reduced then the memory segments’ data bytes from <i>size</i> to its original size are set to 0: newly allocated memory segments are always initialized to 0 byte values.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;ostream&gt;
#include &lt;istream&gt;
#include &lt;bobcat/exception&gt;
#include &lt;bobcat/memorystream&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    MemoryStream ms;
    char ch = ’h’;
    string cmd;
    while (true)
    {
        ios::off_type offset;
        switch (ch)
        {
            case ’h’:
                cout &lt;&lt;
                    &quot;\n&quot;
                    &quot; b     open a MemoryStream for 10k\n&quot;
                    &quot; B x   open a MemoryStream using ID x\n&quot;
                    &quot; h     this info\n&quot;
                    &quot; i     show info about the memory stream\n&quot;
                    &quot; o     show the current absolute offset\n&quot;
                    &quot; q     quit\n&quot;
                    &quot; s x   seek (abs) offset x\n&quot;
                    &quot; x     extract the next line from the current offset\n&quot;
                    &quot; &lt;     insert lines (until empty) at the current &quot;
                                                            &quot;offset\n&quot;
                    &quot; &gt;     extract lines (until EOF) from the current &quot;
                                                            &quot;offset\n&quot;;
            break;
            case ’B’:
            {
                int id;
                cin &gt;&gt; id;
                ms.open(id);
            }
            break;
            case ’b’:
                ms.open(&quot;10k&quot;, true);
            [[fallthrough]];
            case ’i’:
                ms.info(cout);
            break;
            case ’o’:
                cout &lt;&lt; ms.seekg(0, ios::cur).tellg() &lt;&lt; ’\n’;
            break;
            case ’q’:
            return 0;
            case ’s’:
            {
                size_t offset;
                cin &gt;&gt; offset;
                cout &lt;&lt; &quot;tellg: &quot; &lt;&lt; ms.seekg(offset).tellg() &lt;&lt; ’\n’;
            }
            break;
            case ’x’:
            {
                string line;
                if (getline(ms, line))
                    cout &lt;&lt; line &lt;&lt; ’\n’;
                else
                {
                    cout &lt;&lt; &quot;No lines available\n&quot;;
                    ms.clear();
                }
            }
            break;
            case ’&lt;’:
            {
                cin.ignore(100, ’\n’);
                while (true)
                {
                    string line;
                    getline(cin, line);
                    if (line.empty())
                        break;
                    ms &lt;&lt; line &lt;&lt; endl;
                }
            }
            break;
            case ’&gt;’:
            {
                string line;
                while (getline(ms, line))
                    cout &lt;&lt; line &lt;&lt; ’\n’;
                ms.clear();
                ms.seekg(0, ios::end);
            }
            break;
            default:
                cout &lt;&lt; &quot;request `&quot; &lt;&lt; ch &lt;&lt; &quot;’ not implemented\n&quot;;
            break;
        }
        cout &lt;&lt; &quot;? &quot;;
        cin &gt;&gt; ch;
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/memorystream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b>memorybuf</b>(3bobcat), <b>memoryreadme</b>(7bobcat), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)</p> <h2>BUGS</h2>
<p>None reported</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
