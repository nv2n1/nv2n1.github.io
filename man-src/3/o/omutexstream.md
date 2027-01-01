---
title: "omutexstream(3)"
name: "omutexstream"
section: "3"
letter: "o"
url: "/docs/linux/man/3-omutexstream/"
description: "FBB::OMutexStream – Offers mutex protected std::ostream facilities"
---

<p>FBB::OMutexStream – Offers mutex protected std::ostream facilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/omutexstream&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>In multi-threaded programs output written by different threads to the same output stream may be intermixed due to context switches. This is prevented by using mutexes: before writing to the output stream a mutex lock is acquired, releasing the lock once the output is completed.</p>
<p><i>OMutexStream</i> supports writing to output streams while handling the mutex locks. The <i>OMutexStream</i> object itself is initialized with the <i>std::ostream</i> object to receive the information written to the <i>OMutexStream</i> object. This object, like <i>std::cout</i> and <i>std::err</i> usually is defined as a globally accessible object. When inserting information into the <i>OMutexStream</i> object <i>OMutexStream</i> first returns an <i>OMutexStream::Out</i> object, whose constructor locks the <i>OMutexStream::Out</i> mutex. The <i>OMutexStream::Out</i> object’s lifetime ends at the end of the insertion statement, and at that time its destructor releases the lock.</p>
<p>In many cases this is appropriate. Especially when statements end in newlines (<i>’\n’</i> or <i>endl</i>) this results in clean output. In some cases this approach doesn’t work. Consider the situation where the output is produced by a series of iterations in a <i>for</i>-statement. For these cases <i>OMutexStream</i> offers the member <i>ostream</i> returning an <i>OMutexStream::Out</i> object. As that object also locks the mutex, the lock also remains active during its lifetime. During its lifetime separate <i>OMutexStream</i> insertions expressions may be executed. E.g., the following code fragment will complete all output forcing competing threads to wait:</p>
<pre>    void fun()
    {
        OMutexStream mout{ std::cout }; // create an OMutexStream object
        {
            auto out{ mout.ostream() }  // locks the mutex (lock #1)
            mout &lt;&lt; &quot;Hello &quot;;           // also locks (lock #2, at ;
                                        //             back to lock #1)
            out &lt;&lt; &quot;world\n&quot;;
        }                               // ’out’ releases the lock
    }
        </pre><p>Be careful to restrict the lifetime of the object returned by <i>OMutexStream::ostream()</i>.</p><h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>(via <i>OMutexStream::Out</i>) <i>std::ostream</i></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OMutexStream(std::ostream &amp;out)</b>: <br/> The <i>OMutexStream</i> object is initialized with an <i>std::ostream</i> object.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OMutexStream::Out operator&lt;&lt;(OMutexStream const &amp;mstr, Tp &amp;&amp;tp)</b>: <br/> This member is a function template. Its forwarding reference is passed on to the <i>OMutexStream::Out</i> object constructed by <i>mstr</i>. Since <i>OMutexStream::Out</i> constructors lock the class’s mutex, and since <i>OMutexStream::Out</i> was derived from <i>std::ostream</i> all insertion and other operations that are allowed for <i>std::ostream</i> can also be used for <i>OMutexStream::Out</i> objects.</dd> 
<dt>o</dt> 
<dd><b>OMutexStream::Out operator&lt;&lt;(OMutexStream const &amp;mstr,</b> <b>Ret &amp;(*manip)(Ret &amp;os))</b>: <br/> This member also is a function template. It is used for inserting manipulators without arguments into <i>OMutexStream::Out</i> objects.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OMutexStream::Out ostream() const</b>: <br/> A <i>OMutexStream::Out</i> object is returned that has locked its mutex, and will keep the lock during its lifetime. All functionality of the <i>std::ostream</i> class can also be used for the <i>OMutexStream::Out</i> object returned by <i>ostream</i>.</dd> 
 
<dd>Be careful to restrict the lifetime of the object returned by <i>OMutexStream::ostream()</i> to avoid needlessly long mutex locks.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;thread&gt;
#include &lt;chrono&gt;
#include &lt;cstdlib&gt;
#include &lt;cmath&gt;
#include &lt;ctime&gt;
#include &lt;bobcat/omutexstream&gt;
using namespace std;
using namespace FBB;
OMutexStream mout(cout);
void run(int nr)
{
    for (size_t idx = 0; idx != 3; ++idx)
    {
        mout &lt;&lt; &quot;hello world 1 from thread &quot; &lt;&lt; nr &lt;&lt; &quot;: &quot; &lt;&lt;
                log(rand()) &lt;&lt; endl;
        this_thread::sleep_for(
                chrono::milliseconds(200 + rand() % 800));
       mout &lt;&lt; &quot;hello world 2 from thread &quot; &lt;&lt; nr &lt;&lt; &quot;: &quot; &lt;&lt;
                log(rand()) &lt;&lt; ’\n’;
        this_thread::sleep_for(
                chrono::milliseconds(200 + rand() % 800));
    }
    auto out{ mout.ostream() };
    cout &lt;&lt; nr &lt;&lt; &quot;: &quot; &lt;&lt; out.tellp() &lt;&lt; ’\n’;
}
int main()
{
    srand(time(0));
    thread t1(run, 1);
    thread t2(run, 2);
    thread t3(run, 3);
    thread t4(run, 4);
    t1.join();
    t2.join();
    t3.join();
    t4.join();
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/omutexstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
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
