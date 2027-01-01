---
title: "selector(3)"
name: "selector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selector/"
description: "FBB::Selector – Timed delays, Alarms and Multiple File I/O."
---

<p>FBB::Selector – Timed delays, Alarms and Multiple File I/O.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/selector&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::Selector</b> objects are wrappers around the <b><a href="/docs/linux/man/2-select/">select</a></b>(2) system calls and allow timed delays, alarm functionality and/or multiple file I/O. It requires the use of <i>file descriptors</i>, which are not an official part of <b>C++</b>. However, most operating systems offer <i>file descriptors</i>. Sockets are well-known file descriptors.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Selector()</b>: <br/> This constructor initializes the object.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>void addExceptFd(int fd)</b>: <br/> Adds a filedescriptor to the set of file descriptors that are monitored for exceptions (note these are not <b>C++</b> exceptions. See <i>man 2</i> <i>select</i> for details).</dd> 
<dt>o</dt> 
<dd><b>void addReadFd(int fd)</b>: <br/> Adds a filedescriptor to the set of file descriptors that are monitored for reading.</dd> 
<dt>o</dt> 
<dd><b>void addWriteFd(int fd)</b>: <br/> Adds a filedescriptor to the set of file descriptors that are monitored for writing.</dd> 
<dt>o</dt> 
<dd><b>int exceptFd()</b>: <br/> Returns -1 of no more file descriptors are available in the <i>exception</i> category. Otherwise the next available file descriptor in the <i>exception</i> category is returned. Returning from <i>wait</i>, this function can be called repeatedly until -1 is returned, servicing each available filedescriptor in turn.</dd> 
<dt>o</dt> 
<dd><b>void noAlarm()</b>: <br/> This member prevents any timeout-alarm from occurring.</dd> 
<dt>o</dt> 
<dd><b>int nReady()</b>: <br/> Returns the number of available file descriptors. 0 is returned at a timeout, -1: is returned when <i><a href="/docs/linux/man/2-select/">select</a></i>(2) itself failed.</dd> 
<dt>o</dt> 
<dd><b>int readFd()</b>: <br/> Returns -1 of no more file descriptors are available for reading. Otherwise the next available file descriptor for reading is returned. Returning from <i>wait</i>, this function can be called repeatedly until -1 is returned, servicing each available filedescriptor in turn. Note that the file whose file descriptor is returned by <i>readFd</i> may also be at its end-of-file position. The file is `ready for reading’, but no characters will be returned when trying to read from it due to its end-of-file status. In that case the file descriptor is probably best removed from the set of active file descriptors.</dd> 
<dt>o</dt> 
<dd><b>void rmExceptFd(int fd)</b>: <br/> Removes a filedescriptor from the set of file descriptors that are monitored for exceptions (note these are not <b>C++</b> exceptions. See <i>man 2</i> <i>select</i> for details).</dd> 
<dt>o</dt> 
<dd><b>void rmReadFd(int fd)</b>: <br/> Removes a filedescriptor from the set of file descriptors that are monitored for reading.</dd> 
<dt>o</dt> 
<dd><b>void rmWriteFd(int fd)</b>: <br/> Removes a filedescriptor from the set of file descriptors that are monitored for writing.</dd> 
<dt>o</dt> 
<dd><b>void setAlarm(int sec, int usec = 0)</b>: <br/> This member sets the alarm at the indicated seconds and micro-seconds. If no action occurred on one of the monitored file descriptions following the indicated amount of time, <i>wait</i> will return with <i>nReady</i> returning 0. The requested alarm time (<i>sec + usec / 1e+6</i>) may not be negative and may not exceed <i>std::numeric_limits&lt;int&gt;::max()</i> or an <i>FBB::Exception</i> exception will be thrown. A 0 alarm time specification results in <i>wait</i> returning immediately. To switch off the alarm time use <i>noAlarm</i>.</dd> 
<dt>o</dt> 
<dd><b>int wait()</b>: <br/> This member should be called to wait for activities on the installed file descriptors or timeout-period. The members <i>exceptFd, nReady, readFd</i> and <i>writeFd</i> show their defined behaviors only after <i>wait</i> has returned.</dd> 
 
<dd>It throws an <i>FBB::Exception</i> exception when <b><a href="/docs/linux/man/2-select/">select</a></b>(2) fails, which may very well indicate the end of any available input. An exception is also thrown if the program received a signal.</dd> 
 
<dd>If <i>wait</i> returns normally its return value represents the number of available file descriptors. Note that <i>wait</i> may also return with an input file descriptor returned by <i>readFd</i> of a file at its end-of-file position. The file is `ready for reading’, but no characters will be returned when trying to read from it due to its end-of-file status.</dd> 
<dt>o</dt> 
<dd><b>int writeFd()</b>: <br/> Returns -1 of no more file descriptors are available for writing. Otherwise the next available file descriptor for writing is returned. Returning from <i>wait</i>, this function can be called repeatedly until -1 is returned, servicing each available filedescriptor in turn.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;string&gt;
#include &lt;iostream&gt;
#include &lt;bobcat/selector&gt;
#include &lt;bobcat/exception&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv, char **envp)
try
{
    Selector selector;
    selector.setAlarm(5);               // every 5 secs: alarm fires
    selector.addReadFd(STDIN_FILENO);   // look also at cin
    while (true)
    {
        if (!selector.wait())           // 0: alarm fires
            cout &lt;&lt; &quot;Are you still there?&quot; &lt;&lt; endl;
        else
        {
            string s;
            if (!getline(cin, s) || !s.length())
                return 0;
            cout &lt;&lt; &quot;Thank you for: &quot; &lt;&lt; s &lt;&lt; endl;
        }
    }
}
catch (Exception const &amp;e)
{
    cout &lt;&lt; e.what() &lt;&lt; ’\n’;
    return 1;
}
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/selector</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/2-select/">select</a></b>(2)</p> <h2>BUGS</h2>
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
