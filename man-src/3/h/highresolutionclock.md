---
title: "highresolutionclock(3)"
name: "highresolutionclock"
section: "3"
letter: "h"
url: "/docs/linux/man/3-highresolutionclock/"
description: "FBB::*Clock – classes wrapping std::chrono::*_clock facilities"
---

<p>FBB::*Clock – classes wrapping std::chrono::*_clock facilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/fileclock&gt;
#include &lt;bobcat/highresolutionclock&gt;
#include &lt;bobcat/steadyclock&gt;
#include &lt;bobcat/systemclock&gt;</code></pre><p>Each of these files also includes the std::chrono header file.</p><h2>DESCRIPTION</h2>
<p>The <b>C++</b> <i>std::chrono</i> namespace defines clock-types and their operations. The <b>bobcat</b> <i>*Clock</i> classes define wrappers around the four standard <b>C++</b> clock-types offering interfaces which are easier to handle than the standard <i>std::chrono</i> clocks.</p>
<dl> 
<dt>o</dt> 
<dd><b>FileClock</b> wraps <i>std::chrono::file_clock</i>;</dd> 
<dt>o</dt> 
<dd><b>HighResolutionClock</b> wraps <i>std::chrono::high_resolution_clock</i>;</dd> 
<dt>o</dt> 
<dd><b>SteadyClock</b> wraps <i>std::chrono::steady_clock</i>;</dd> 
<dt>o</dt> 
<dd><b>SystemClock</b> wraps <i>std::chrono::system_clock</i>, and is the commonly used clock type.</dd>
</dl>
<p>Member names of the <b>bobcat</b> clock-classes don’t use underscores. Names consisting of multiple words are `camel-cased’ (like <i>timePoint</i>).</p>
<p>Note:</p>
<p>The type <i>std::chrono::file_clock</i> (and therefore <b>FileClock</b>) is available since the <i>C++-2a</i> standard: specify the <i>--std=c++2a</i> (or more recent) compiler option when using <b>FileClock</b>.</p>
 <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>FBB::ClockTypes</i> <br/> <i>FBB::ClockBase</i> <br/> <i>FBB::HighSysClock</i> <br/>
</p>
<p>these are internally used only classes; their facilities are covered in this man-page.</p>
 <h2>TYPEDEFS AND ENUMS</h2>
<dl> 
<dt>o</dt> 
<dd>The <i>std::chrono</i> types <i>nanoseconds, microseconds, milliseconds,</i> <i>seconds, minutes</i> and <i>hours</i> are also available in the namespace <i>FBB</i>;  </dd>
</dl>
<p><b>Clock Types:</b></p>
<dl> 
<dt>o</dt> 
<dd><i>FBB::FileClock</i> provides the <i>std::chrono::file_clock</i> facilities;</dd> 
<dt>o</dt> 
<dd><i>FBB::HighResolutionClock</i> provides the <i>std::chrono::high_resolution_clock</i> facilities;</dd> 
<dt>o</dt> 
<dd><i>FBB::SteadyClock</i> provides the <i>std::chrono::steady_clock</i> facilities;</dd> 
<dt>o</dt> 
<dd><i>FBB::SystemClock</i> provides the <i>std::chrono::system_clock</i> facilities.  </dd>
</dl>
<p><b>Sub-types:</b></p>
<dl> 
<dt>o</dt> 
<dd><i>Duration</i>: each clock type defines the type <i>Duration</i> as <i>std::chrono::duration&lt;int64_t, std::nano&gt;</i>;</dd> 
<dt>o</dt> 
<dd><i>Period</i>: the sub-type <i>period</i> of the <i>Duration</i> type. In practice its subtypes <i>den (DenType)</i> and <i>num (NumType)</i> are used;</dd> 
<dt>o</dt> 
<dd><i>DenType</i>: the denominator type of the <i>ratio</i> type used by the clock type (see also the static member <i>den</i>);</dd> 
<dt>o</dt> 
<dd><i>NumType</i>: the numerator type of the <i>ratio</i> type used by the clock type (see also the static member <i>num</i>);  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<p>The constructors are illustrated for <i>SystemClock</i> but are also available for the other clock types.</p>
<dl> 
<dt>o</dt> 
<dd><b>SystemClock(SystemClock::TimePoint = SystemClock::now())</b>: <br/> each clock-constructor can be initialized with a time point. By default the clock’s time point is initialized by the time point returned by the clock type’s static <i>now</i> member;</dd> 
<dt>o</dt> 
<dd><b>SystemClock(Clock const &amp;otherClock)</b>: <br/> each clock type can be initialized with another clock type object (except for a <i>SteadyClock</i> type object): when constructed they refer to the same points in time.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>OVERLOADED OPERATORS</h2>
<p>Using <i>DurationType</i> to represent <i>std::chrono::duration&lt;int64_t, Ratio&gt;</i>, where <i>Ratio</i> is a <i>std::ratio</i> type (for clocks <i>Ratio</i> equals <i>nano</i>).</p>
<dl> 
<dt>o</dt> 
<dd><b>ClockType &amp;operator+=(DurationType const &amp;amount)</b>: <br/> adds <i>amount</i> to the current clock’s <i>TimePoint</i>. E.g., <pre>    SystemClock sc;
    sc += 1h;
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>ClockType &amp;operator+=(int secs);</b>: <br/> adds <i>secs</i> seconds to the current clock’s <i>TimePoint</i>;</dd> 
<dt>o</dt> 
<dd><b>ClockType &amp;operator-=(DurationType const &amp;amount);</b>: <br/> subtracts <i>amount</i> from the current clock’s <i>TimePoint</i>. Not available for <i>SteadyClock</i>;</dd> 
<dt>o</dt> 
<dd><b>ClockType &amp;operator-=(int secs);</b>: <br/> subtracts <i>secs</i> seconds from the current clock’s <i>TimePoint</i>;</dd> 
<dt>o</dt> 
<dd><b>SteadyClock &amp;operator-=(SteadyClock const &amp;rhs)</b>: <br/> only available for class <i>SteadyClock</i>: <i>rhs.elapsed()</i> is subtracted from the current object’s time-point. See also the functions <i>since</i> and <i>countSince</i> below.</dd> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out, ClockType const &amp;clock)</b>: <br/> not available for <i>SteadyClock</i>; <i>clock’s</i> (UTC) <i>TimePoint</i> is inserted into <i>out</i>. E.g., <pre>    cout &lt;&lt; SystemClock{};  // could insert 
                            // 2025-01-04 08:25:10.035509381
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>ClockType operator+(Type1 const &amp;lhs, Type2 const &amp;rhs)</b>: <br/> not available for <i>SteadyClock</i>. Either <i>Type1</i> or <i>Type2</i> must be an <b>FBB</b> Clock type (like <i>SystemClock</i>). The other type can either be an <i>int</i> (representing number of seconds) or a <i>DurationType</i> (like <i>seconds, hours</i>). A clock object of the same type as the <i>Clock</i> argument is returned, whose <i>TimePoint</i> is initialized to the sum of the argument’s <i>TimePoint</i> and the value of the other argument;</dd> 
<dt>o</dt> 
<dd><b>ClockType operator-(ClockType const &amp;lhs, Type const &amp;rhs)</b>: <br/> both argument types can be <i>SteadyClock</i>. As <i>SteadyClock</i> objects are used for timing purposes this operator returns a <i>SteadyClock</i> object whose time specification is equal to the difference of the <i>lhs</i> and <i>rhs</i> time specifications (see also the functions <i>since</i> and <i>countSince</i> below). <br/> Otherwise the <i>lhs</i> argument must be an <b>FBB</b> Clock type (like <i>SystemClock</i>), and <i>Type</i> can either be an <i>int</i> (representing number of seconds) or a <i>DurationType</i> (like <i>seconds, hours</i>), returning a clock object whose <i>TimePoint</i> is initialized to the difference of the <i>lhs’s</i> <i>TimePoint</i> and the <i>rhs</i> value;  </dd>
</dl> <h2>FREE FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>auto toClock&lt;DestClock&gt;(ClockType const &amp;clock)</b>: <br/> returns the <i>DestClock::TimePoint</i> corresponding to the <i>TimePoint</i> of <i>clock</i>. It is not available for conversions from or to the <i>SteadyClock</i> type. E.g., <pre>    FileClock fc;
    cout &lt;&lt; toClock&lt;SystemClock&gt;(fc) &lt;&lt; ’\n’;
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>double toDouble&lt;Duration&gt;(ClockType const &amp;src)</b>: <br/> returns the <i>double</i> value corresponding to <i>ClockType’s</i> <i>std::chrono::duration</i> converted to the <i>Duration</i> <i>std::chrono::duration</i>. E.g., <pre>    
    toDouble&lt;hours&gt;(90min); // returns 1.5
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>Dest toDuration(Src const &amp;src)</b>: <br/> returns <i>src’s Duration</i> converted to the (at least as precise) <i>Dest</i> duration. E.g., <pre>    
    toDuration&lt;seconds&gt;(1min).count(); // returns 60
 </pre>  </dd>
</dl> <h2>ADDITIONAL STEADYCLOCK FREE FUNCTIONS</h2>
<p>The <i>SteadyClock</i> type is primarily used for timing purposes. The following two functions are available for <i>SteadyClock</i> objects:</p>
<dl> 
<dt>o</dt> 
<dd><b>SteadyClock::Duration since(SteadyClock const &amp;time0)</b>: <br/> The difference in nanoseconds (<i>Durations</i>) of a local <i>SteadyClock</i> object and <i>time0</i> is returned. E.g., <pre>    SteadyClock start;
    // do something
    cout &lt;&lt; &quot;Elapsed time: &quot; &lt;&lt; since(start) &lt;&lt; ’\n’;
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>size_t countSince(SteadyClock const &amp;time0)</b>: <br/> Same as the previous function, but the number of nanoseconds are returned as a <i>size_t</i> value.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>All of the following members are available for each of <b>bobcat’s</b> clock types:</p>
<dl> 
<dt>o</dt> 
<dd><b>long int count()</b>: <br/> returns <i>timePoint’s value</i>. The clock types have members <i>timePoint()</i>: this member returns the number of nano seconds as an integral value since the beginning of the clock’s era. E.g., <pre>    FileClock{}.clock();  // returns, e.g., 
                          // -4701673791896351066
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>static long int ClockTypes::count(TimePoint const &amp;timePoint)</b>: <br/> returns <i>timePoint’s value</i>. This function can also be used for <i>SteadyClock</i> objects. E.g., <pre>    ClockTypes::count(SteadyClock::now());  // returns, e.g., 
                                            // 8310904806233
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>static DenType::den()</b>: <br/> returns the denominator of the <i>ratio</i> used by the clocks (= 1’000’000’000);</dd> 
<dt>o</dt> 
<dd><b>Duration elapsed() const</b>: <br/> returns the <i>Duration</i> value of the current <i>Clock</i> object (= number of nano-seconds since the beginning of the clock’s era). E.g., <pre>    SystemClock{}.elapsed();    // returns, e.g., 
                                // 1735989478991599467ns
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>static Duration ClockTypes::elapsed(TimePoint const &amp;timePoint)</b>: <br/> returns <i>timePoint’s Duration</i>. Clock types have members <i>timePoint()</i> returning the clock’s time point;</dd> 
<dt>o</dt> 
<dd><b>static TimePoint max()</b>: <br/> returns the <i>TimePoint</i> of the used clock type corresponding to the clock’s maximum (UTC) time. E.g., <pre>    cout &lt;&lt; SystemClock::max();     // inserts:
                                    // 2262-04-11 23:47:16...
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>static TimePoint min()</b>: <br/> returns the <i>TimePoint</i> of the used clock type corresponding to the clock’s minimum (UTC) time;</dd> 
<dt>o</dt> 
<dd><b>static TimePoint now()</b>: <br/> returns the <i>TimePoint</i> of the used clock type corresponding to the current (UTC) time. E.g., <pre>    cout &lt;&lt; SystemClock::now() &lt;&lt; ’\n’;
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>static NumType::num()</b>: <br/> returns the numerator of the <i>ratio</i> used by the clocks (= 1);</dd> 
<dt>o</dt> 
<dd><b>static Period period()</b>: <br/> returns the clock’s <i>Period</i> (having members <i>den</i> and <i>num</i>);</dd> 
<dt>o</dt> 
<dd><b>TimePoint const &amp;timePoint() const</b>: <br/> returns the object’s <i>TimePoint</i>;</dd> 
<dt>o</dt> 
<dd><b>double toDouble&lt;Dest&gt;() const</b>: <br/> returns the <i>double</i> value corresponding to the object’s <i>std::chrono::duration</i> converted to the <i>Dest</i> <i>std::chrono::duration</i>. E.g., <pre>    SystemClock{}.toDouble&lt;hours&gt;(); // returns, e.g., 482221
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>static Duration zero()</b>: <br/> returns the clock’s <i>Duration</i> representing 0 nanoseconds;  </dd>
</dl> <h2>ADDITIONAL SYSTEM / HIGHRESOLUTION CLOCK MEMBERS</h2>
<p>Primarily for displaying the clock’s time the <i>SystemClock</i> and <i>HighResolutionClock</i> classes support these members:</p>
<dl> 
<dt>o</dt> 
<dd><b>std::time_t timeT() const</b>: <br/> returns the object’s <i>TimePoint</i> converted to <i>time_t</i> (cf. <b><a href="/docs/linux/man/3-time/">time</a></b>(3));</dd> 
<dt>o</dt> 
<dd><b>Clock &amp;setTime(std::time_t seconds)</b>: <br/> returns the current object after resetting its <i>TimePoint</i> to its <i>time_t</i> argument;</dd> 
<dt>o</dt> 
<dd><b>Clock const &amp;operator()(char const *putTime,</b> <b>bool localTime = true) const</b>: <br/> prepares the current object for the next insertion operator, using the <i>putTime</i> specification to configure the <i>std::put_time</i> manipulator (cf. <i>C++ Annotations</i>, section 6.4.4 (The `put_time’ manipulator)). By default the time is displayed using the local time. When the 2nd argument is <i>false</i> the time is displayed in <i>UTC</i>. When the current object is inserted into a <i>std::ostream</i> after calling this member the <i>put_time</i> manipulator is used only once. By calling this member again <i>put_time</i> is repeatedly used. E.g., <pre>    SystemClock sc;
    cout &lt;&lt;                     // inserts, e.g.,
        sc(&quot;%Y&quot;) &lt;&lt; ’\n’ &lt;&lt;     // 2025
        sc(&quot;%y&quot;) &lt;&lt; ’\n’ &lt;&lt;     // 25
        sc &lt;&lt; ’\n’;             // 2025-01-04 14:18:47...
 </pre>  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;thread&gt;
#include &lt;bobcat/fileclock&gt; 
#include &lt;bobcat/highresolutionclock&gt; 
#include &lt;bobcat/steadyclock&gt; 
#include &lt;bobcat/systemclock&gt; 
using namespace std;
using namespace FBB;
int main()
{
    SystemClock sysNow{  };
    cout &lt;&lt; &quot;system clock at &quot; &lt;&lt; sysNow    &lt;&lt; &quot;\n&quot;
            &quot;elapsed: &quot; &lt;&lt; sysNow.elapsed() &lt;&lt; &quot;\n\n&quot;;
                                    // same timespec, elapsed ns.
    FileClock fileNow{ sysNow };    // is clock-specific
    cout &lt;&lt; &quot;file clock at &quot; &lt;&lt; fileNow &lt;&lt; &quot;\n&quot;
            &quot;elapsed: &quot; &lt;&lt; fileNow.elapsed() &lt;&lt; &quot;\n\n&quot;;
    SystemClock sysNow2{ fileNow };
    cout &lt;&lt; &quot;system clock at &quot; &lt;&lt; sysNow2 &lt;&lt; &quot;\n&quot;
            &quot;elapsed: &quot; &lt;&lt; sysNow2.elapsed() &lt;&lt; &quot;\n\n&quot;;
    cout &lt;&lt; sysNow2(&quot;%Y %b %d, %H:%M:%S&quot;)           &lt;&lt; &quot;\n&quot;
            &quot;\n&quot;
            &quot;minimum time: &quot; &lt;&lt; sysNow2.min()       &lt;&lt; &quot;\n&quot;
            &quot;maximum time: &quot; &lt;&lt; SystemClock::max()  &lt;&lt; &quot;\n\n&quot;;
    // conversion to less precise time specification:
    cout &lt;&lt; &quot;100 minutes is &quot; &lt;&lt; toDouble&lt;hours&gt;(100min) &lt;&lt; &quot; hours\n\n&quot;;
    HighResolutionClock hrc{ fileNow };
    cout &lt;&lt; &quot;high resolution clock at &quot; &lt;&lt; hrc &lt;&lt; &quot;\n\n&quot;;
    SteadyClock sc0;            // computing ’since’ itself takes several
    auto passed = since(sc0);   // (variable) hundred nano seconds
    cout &lt;&lt; &quot;sc0 since: &quot; &lt;&lt; passed &lt;&lt; ’\n’;
    SteadyClock sc;
    this_thread::sleep_for(1s);
    cout &lt;&lt; 
        &quot;ELAPSED:  &quot; &lt;&lt; since(sc) &lt;&lt; ’\n’ &lt;&lt;
        &quot;(small delay...)\n&quot;
        &quot;as count: &quot; &lt;&lt; countSince(sc) &lt;&lt; &quot;\n\n&quot;;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/fileclock</i>, - the <i>FileClock</i> class interface <br/> <i>bobcat/highresulutionclock</i> - the <i>HighResolutionClock</i> class interface <br/> <i>bobcat/steadyclock</i> - the <i>SteadyClock</i> class interface <br/> <i>bobcat/systemclock</i> - the <i>SystemClock</i> class interface</p>
 <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-time/">time</a></b>(3),</p> <h2>BUGS</h2>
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
