---
title: "readlinehistory(3)"
name: "readlinehistory"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readlinehistory/"
description: "FBB::ReadLineHistory – std::streambuf offering line-editing and history"
---

<p>FBB::ReadLineHistory – std::streambuf offering line-editing and history</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/readlinebuf&gt;
Linking option: -lbobcat -lreadline</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FBB::ReadLineHistory</b> object offers access to the history maintained by <b>FBB::ReadLineBuf</b> and <b>ReadLineStream</b> objects.</p>
<p>The latter two classes use Gnu’s readline library to allow editing of input lines. The accumulated history of these objects can be accessed from the <b>ReadLineHistory</b> object.</p>
<p>Since Gnu’s readline library maintains global data there can only be one history. The <b>ReadLineHistory</b> class is therefore, like <b>ReadLineBuf</b> a singleton. (Gnu’s readline library does, however, offer functions allowing programs to use multiple histories. So it would in principle be possible to design a non-singleton <i>ReadLineHistory</i> class. Since programs normally only interact with a single terminal, there is probably little use for non-singleton <b>ReadLineHistory</b> class).</p>
<p>The <b>ReadLineHistory</b> class encapsulates history access. It offers limited facilities: either forward or backward iterations over the history are offered as well as reading and writing the history from/to streams. When reading the history from a stream it replaces the currently available lines in Gnu’s readline history. The content of the history lines and --if defined-- the timestamps of the lines in the history can be obtained using iterators defined by <b>ReadLineHistory</b>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>NESTED TYPES</h2>
<p>The class <b>ReadLineHistory</b> defines the following nested types:</p>
<p><b>HistoryElement</b></p>
<p>The iterators made available by the <b>ReadLineHistory</b> object provide access to a <b>HistoryElement</b> object. These objects can be copied and assigned to each other, but user programs cannot otherwise construct <b>HistoryElement</b> objects.</p>
<p>The class <b>HistoryElement</b> has but two members:</p>
<dl> 
<dt>o</dt> 
<dd><i>char const *line() const</i> returns the content of the history line to which a <b>ReadLineHistory</b> iterator refers;</dd> 
<dt>o</dt> 
<dd><i>char const *timestamp() const</i> returns the timestamp (if defined) of the history line to which a <b>ReadLineHistory</b> iterator refers;  </dd>
</dl>
<p><b>const_iterator</b> and <b>const_reverse_iterator</b></p>
<p>The iterators returned by members of the class <b>ReadLineHistory</b> are input iterators, pointing to <b>HistoryElement</b> objects. As they are input iterators modification of the history elements to which they refer is not allowed.</p>
<p>The class <b>const_iterator</b> allows iterations from the first to the last history element, the class <b>const_reverse_iterator</b> allows iterations from the last back to the first history element.</p>
<p>The iterators can be incremented, compared for (in)equality and offer <i>operator*</i> and <i>operator-&gt;</i> members, offering access to, respectively, <b>HistoryElement</b> objects and their addresses.</p> <h2>CONSTRUCTORS</h2>
<p>As the class <b>ReadLineHistory</b> is a singleton class, there are no publicly available constructors, nor are assignment operators available.</p> <h2>STATIC MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>ReadLineHistory &amp;instance()</b>: <br/> A reference to the <b>ReadLineHistory</b> object is returned. If any history has been accumulated it can immediately be retrieved. Using this static member will not affect the way the <b>ReadLineHistory</b> object handles timestamps when saving or retrieving history lines. When initially constructed the <i>ReadLineHistory</i> object assumes that timestamps are not used.</dd> 
<dt>o</dt> 
<dd><b>ReadLineHistory &amp;instance(bool useTimestamps)</b>: <br/> A reference to the <b>ReadLineHistory</b> object is returned. If any history has been accumulated it can immediately be retrieved. The <i>useTimestamps</i> parameter defines the way history lines are read from or written to a stream. When specifying <i>true</i> the history inserted into a stream will include timestamps (which may be empty if no timestamps were recorded). Likewise, when extracting the history timestamps are extracted too (which may also be empty). When specifying <i>false</i> no timestamps are read or written. A mismatch between the actual content of the stream from which the history is extracted and the <i>useTimestamps</i> parameter will results in unexpected behavior.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>ReadLineHistory::const_iterator begin() const</b>: <br/> An input iterator pointing to the first history line is returned.</dd> 
<dt>o</dt> 
<dd><b>ReadLineHistory::const_iterator end() const</b>: <br/> An input iterator pointing beyond the last history line is returned.</dd> 
<dt>o</dt> 
<dd><b>size_t maxSize() const</b>: <br/> The maximum number of lines that can be stored in the history is returned. After collecting a history of <i>maxSize</i> lines, the next line entered will cause the initial history line to be removed from the history, making room for the next line to be added at the end of the history.</dd> 
<dt>o</dt> 
<dd><b>ReadLineHistory::const_reverse_iterator rbegin() const</b>: <br/> An input iterator pointing to the last history line is returned. Incrementing this iterator will access the previous line in the history.</dd> 
<dt>o</dt> 
<dd><b>ReadLineHistory::const_reverse_iterator rend() const</b>: <br/> An input iterator pointing before the first history line is returned.</dd> 
<dt>o</dt> 
<dd><b>ReadLineHistory &amp;setTimestamps(bool useTimestamps)</b>: <br/> xThe current status of the timestamps usage is set according to the value of its parameter. When <i>true</i> inserting and extracting history will include the timestamps. No timestamps are inserted or extracted when <i>false</i>. It returns a reference to the updated <b>ReadLineHistory</b> object, allowing constructions like (assuming the availability of <i>ReadLineHistory &amp;history</i>): <pre>    cout &lt;&lt; history.setTimestamps(true);
        </pre> </dd> 
<dt>o</dt> 
<dd><b>size_t size() const</b>: <br/> The number of lines currently stored in the history is returned.</dd> 
<dt>o</dt> 
<dd><b>bool timestamps() const</b>: <br/> The current status of the timestamps usage is returned. When returning <i>true</i> inserting and extracting history will include the timestamps. No timestamps are inserted or extracted when this member returns <i>false</i>  </dd>
</dl> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::istream &amp;operator&gt;&gt;(std::istream &amp;in, ReadLineHistory &amp;his)</b>: <br/> The history available at the <i>in</i> stream is extracted to become the current history, replacing the existing (Gnu readline) history by the history read from <i>in</i>. The <i>useTimestamp</i> status determines whether timestams are extracted (if <i>true</i>) or not (if <i>false</i>). If extracting the history from <i>in</i> fails an exception is thrown.</dd> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out,</b> <b>ReadLineHistory &amp;his)</b>: <br/> The current history is written to the <i>out</i> stream. The <i>useTimestamp</i> status determines whether timestams are inserted (if <i>true</i>) or not (if <i>false</i>).  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;algorithm&gt;
#include &lt;fstream&gt;
#include &lt;bobcat/datetime&gt;
#include &lt;bobcat/readlinestream&gt;
#include &lt;bobcat/readlinehistory&gt;
using namespace std;
using namespace FBB;
void showHis(ReadLineHistory::HistoryElement const &amp;element)
{
    cout &lt;&lt; element.timestamp() &lt;&lt; &quot; &quot; &lt;&lt; element.line() &lt;&lt; ’\n’;
}
string timestamp()
{
    return DateTime().rfc2822();
};
int main(int argc, char **argv)
{
    ReadLineStream in(&quot;? &quot;, ReadLineBuf::EXPAND_HISTORY);
    in.useTimestamps(&amp;timestamp);
    cout &lt;&lt; &quot;Enter some lines, end the input using ctrl-d\n&quot;;
    string line;
    while (getline(in, line))
        ;
                                            // argument means: write/read
                                            // history timestamps
    ReadLineHistory &amp;history = ReadLineHistory::instance(argc &gt; 1);
    cout &lt;&lt; &quot;All lines, from the first to the last:\n&quot;;
    for_each(history.begin(), history.end(), showHis);
    cout &lt;&lt; &quot;\n&quot;
            &quot;Again: all lines, from the first to the last:\n&quot;;
    for_each(history.begin(), history.end(), showHis);
    cout &lt;&lt; &quot;\n&quot;
            &quot;All lines, from the last to the first:\n&quot;;
    for_each(history.rbegin(), history.rend(), showHis);
    cout &lt;&lt; &quot;\n&quot;
            &quot;History out and in:\n&quot;
            &quot;\n&quot;;
    ofstream hisout(&quot;history.out&quot;);
    hisout &lt;&lt; history;
    hisout.close();
    ifstream hisin(&quot;history.out&quot;);
    hisin &gt;&gt; history;
    cout &lt;&lt; &quot;All lines, from the first to the last:\n&quot;;
    for_each(history.begin(), history.end(), showHis);
    cout &lt;&lt; &quot;\n&quot;
            &quot;All lines, from the last to the first:\n&quot;;
    for_each(history.rbegin(), history.rend(), showHis);
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/readlinehistory</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3), <b>readlinebuf</b>(3bobcat), <b>readlinestream</b>(3bobcat)</p> <h2>BUGS</h2>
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
