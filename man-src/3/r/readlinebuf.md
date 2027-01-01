---
title: "readlinebuf(3)"
name: "readlinebuf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readlinebuf/"
description: "FBB::ReadLineBuf – std::streambuf offering line-editing and history"
---

<p>FBB::ReadLineBuf – std::streambuf offering line-editing and history</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/readlinebuf&gt;
Linking option: -lbobcat -lreadline</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FBB::ReadLineBuf</b> object may be used as a <i>std::streambuf</i> of <i>std::istream</i> objects, allowing line-editing and history manipulation.</p>
<p>The <b>ReadLineBuf</b> class uses Gnu’s readline library to allow editing of input lines. The <i>ReadLineBuf</i> object can be used to construct a <i>std::istream</i> allowing in-line editing of lines read from the terminal. All lines may be preceded by a configurable prompt.</p>
<p>Since Gnu’s readline library operates on global data there can only be one <b>ReadLineBuf</b> object. Therefore <b>ReadLineBuf</b> is a singleton class: in any program there can only be one <b>ReadLineBuf</b> object (Gnu’s readline library does, however, offer functions allowing programs to use multiple histories. So it would in principle be possible to design a non-singleton <i>ReadLineBuf</i> class. Since programs normally only interact with a single terminal, there is probably little use for non-singleton <b>ReadLineBuf</b> class).</p>
<p><b>ReadLineBuf</b> offers editing capabilities while the user is entering lines. Like Gnu’s <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) function, the line editing commands are by default similar to those of <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1), but can easily be reconfigured, e.g. to offer <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1)-like characteristics.</p>
<p>History manipulation is provided as an option. The collected history may be accessed for reading using an <b>FBB::ReadLineHistory</b> object.</p>
<p>Specific information about the facilities offered by the Gnu software used by <b>ReadLineBuf</b> is provided in the GNU Readline Library documentation (<i>http://cnswww.cns.cwru.edu/php/chet/readline/rltop.html</i>).</p>
<p>Gnu’s <i>readline</i> function reads its information from the standard input file. Programs using <i>ReadLineBuf</i> should normally not extract information from <i>std::cin</i>. However, as the standard input file has a file descriptor (0), redirection should be possible (e.g., using <i>FBB::Redirector</i>).</p>
<p>When the command line is kept, history expansion is offered as an option. History expansion introduces words from the history list into the input stream, making it easy to repeat commands, to insert elements of a previous input line into the current input line, or to fix errors in previous command lines.</p>
<p>History expansion is usually performed immediately after a complete line is read.</p>
<p>The line selected from the history is called the <i>event</i>, and the portions of that line that are processed are called <i>words</i>. Various modifiers are available to manipulate selected words. This is comparable to the way a program like <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) breaks up its input line into `words’.</p>
<p>History expansion is introduced by the use of the history expansion character, by default equal to the <i>!</i>-character. Only backslash (<i>\</i>) and single quotes can change the history expansion character into a normal character.</p>
<p>The remainder of this section is copied almost verbatim from the <b><a href="/docs/linux/man/3-history/">history</a></b>(3) man-page. The reader is referred to that man-page or to the Gnu History Library documentation for further details.</p>
<p>The following <b>event designators</b> are supported:</p>
<dl> 
<dt>o</dt> 
<dd><i>!</i>: starts a history substitution, except when followed by a blank, newline, <i>=</i> or <i>(</i>.</dd> 
<dt>o</dt> 
<dd><i>!n</i>: refers to command line n.</dd> 
<dt>o</dt> 
<dd><i>!-n</i>: refers to the current command line minus n.</dd> 
<dt>o</dt> 
<dd><i>!!</i> refers to the previous command. This is a synonym for `!-1’.</dd> 
<dt>o</dt> 
<dd><i>!string</i> refers to the most recent command starting with string.</dd> 
<dt>o</dt> 
<dd><i>!?string[?]</i> refers to the most recent command containing string. The trailing <i>?</i> may be omitted if string is followed immediately by a newline.</dd> 
<dt>o</dt> 
<dd><i>^string1^string2^</i> (quick substitution) repeats the last command, replacing <i>string1</i> with <i>string2</i>. Equivalent to <i>!!:s/string1/string2/</i>.</dd> 
<dt>o</dt> 
<dd><i>!#</i> the entire command line typed so far.  </dd>
</dl>
<p><b>Word Designators</b></p>
<p>Word designators are used to select desired words from the event. A <i>:</i> separates the event specification from the word designator. It may be omitted if the word designator begins with a <i>^, $, *, -</i>, or <i>%</i>. Words are numbered from the beginning of the line, with the first word being denoted by 0 (zero). Words are inserted into the current line separated by single spaces.</p>
<dl> 
<dt>o</dt> 
<dd><i>0</i> (zero) The zeroth word. For the shell, this is the command word.</dd> 
<dt>o</dt> 
<dd><i>n</i> The nth word.</dd> 
<dt>o</dt> 
<dd><i>^</i> The first argument. That is, word 1.</dd> 
<dt>o</dt> 
<dd><i>$</i> The last argument.</dd> 
<dt>o</dt> 
<dd><i>%</i> The word matched by the most recent <i>?string?</i> search.</dd> 
<dt>o</dt> 
<dd><i>x-y</i> A range of words; `-y’ abbreviates `0-y’.</dd> 
<dt>o</dt> 
<dd><i>*</i> All of the words but the zeroth. This is a synonym for <i>1-$</i>. It is not an error to use * if there is just one word in the event; the empty string is returned in that case.</dd> 
<dt>o</dt> 
<dd><i>x*</i> Abbreviates <i>x-$</i>.</dd> 
<dt>o</dt> 
<dd><i>x-</i> Abbreviates <i>x-$</i> like <i>x*</i>, but omits the last word. If a word designator is supplied without an event specification, the previous command is used as the event.</dd>
</dl>
<p><b>Modifiers</b></p>
<p>After the optional word designator, there may appear a sequence of one or more of the following modifiers, each preceded by a <i>:</i>.</p>
<dl> 
<dt>o</dt> 
<dd><i>h</i> removes a trailing file name component, leaving only the head.</dd> 
<dt>o</dt> 
<dd><i>t</i> removes all leading file name components, leaving the tail.</dd> 
<dt>o</dt> 
<dd><i>r</i> removes a trailing suffix of the form <i>.xxx</i>, leaving the basename.</dd> 
<dt>o</dt> 
<dd><i>e</i> removes all but the trailing suffix.</dd> 
<dt>o</dt> 
<dd><i>p</i> prints the new command but does not execute it.</dd> 
<dt>o</dt> 
<dd><i>q</i> quotes the substituted words, escaping further substitutions.</dd> 
<dt>o</dt> 
<dd><i>x</i> quotes the substituted words as with q, but break into words at blanks and newlines.</dd> 
<dt>o</dt> 
<dd><i>s/old/new/</i> substitutes new for the first occurrence of old in the event line. Any delimiter can be used in place of <i>/</i>. The final delimiter is optional if it is the last character of the event line. The delimiter may be quoted in old and new with a single backslash. If <i>&amp;</i> appears in new, it is replaced by old. A single backslash will quote the <i>&amp;</i>. If <i>old</i> is null, it is set to the last old substituted, or, if no previous history substitutions took place, the last string in a <i>!?string[?]</i> search.</dd> 
<dt>o</dt> 
<dd><i>&amp;</i> repeats the previous substitution.</dd> 
<dt>o</dt> 
<dd><i>g</i> Causes changes to be applied over the entire event line. This is used in conjunction with <i>:s</i> (e.g., <i>:gs/old/new/</i>) or <i>:&amp;</i>. If used with <i>:s</i>, any delimiter can be used in place of <i>/</i>, and the final delimiter is optional if it is the last character of the event line. An a may be used as a synonym for <i>g</i>.</dd> 
<dt>o</dt> 
<dd><i>G</i> Apply the following <i>s</i> modifier once to each word in the event line.  </dd>
</dl> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>std::streambuf</i></p> <h2>ENUMERATIONS</h2>
<p>The <i>enum Type</i> defines the following value:</p>
<dl> 
<dt>o</dt> 
<dd><i>DONT_EXPAND_HISTORY</i>: history expansion is not requested;</dd> 
<dt>o</dt> 
<dd><i>EXPAND_HISTORY</i>: history expansion is requested.  </dd>
</dl>
<p>The <i>enum Expansion</i> provides meaningful return values for the history expansion process. Its values are:</p>
<dl> 
<dt>o</dt> 
<dd><i>DONT_EXEC</i>: history expansion succeeded, but the expanded line should not be executed. E.g., after entering the line <pre>    ls *
        </pre> the line <pre>    !!:p
        </pre> should cause the using program to <i>display</i>, rather than exectute <i>ls</i> <i>*</i>. Note that interpretation of this expansion return value is not the task of the <b>ReadLineBuf</b> object, but of the program using the <b>ReadLineBuf</b> object.</dd> 
<dt>o</dt> 
<dd><i>ERROR</i>: the history expansion failed. See also the member <i>expansionError</i> below;</dd> 
<dt>o</dt> 
<dd><i>EXPANDED</i>: the history expansion succeeded;</dd> 
<dt>o</dt> 
<dd><i>NO_EXPANSION</i>: no history expansion took place.  </dd>
</dl> <h2>STATIC MEMBERS</h2>
<dl> 
<dt>o</dt> 
<dd><b>ReadLineBuf &amp;initialize(std::string const &amp;prompt = &quot;&quot;, Type type =</b> <b>NO_EXPANSION)</b>: <br/> This static member returns the <i>ReadLineBuf</i> using an initial prompt, using a history of at most <i>std::numeric_limits&lt;int&gt;::max()</i> lines, and by default not using history expansion. If the object has already been initialized a <i>logic_error</i> exception is thrown.</dd> 
<dt>o</dt> 
<dd><b>ReadLineBuf &amp;initialize(std::string const &amp;prompt, size_t historySize,</b> <b>Type type = NO_EXPANSION)</b>: <br/> This static member initializes the <i>ReadLineBuf</i> using an initial prompt, an initial history of a predefined maximum size, and by default not using history expansion. Specifying a history size 0 results in no history being kept, any value equal to or exceeding the predefined constant <i>std::numeric_limits&lt;int&gt;::max()</i> results in a history of at most <i>std::numeric_limits&lt;int&gt;::max()</i> lines. If no history is requested but <i>type</i> is specified as <i>EXPAND_HISTORY</i> a <i>logic_error</i> exception is thrown. A <i>logic_error</i> is also thrown if the object has already been initialized.</dd> 
<dt>o</dt> 
<dd><b>ReadLineBuf &amp;instance()</b>: <br/> This static member returns the already initialized <i>ReadLineBuf</i> object. If the object has not yet been initialized a <i>logic_error</i> exception is thrown.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<p>As the class <b>ReadLineBuf</b> is a singleton class it offers no public constructors, nor are overloaded assignment operators available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::streambuf</b> are available, as <b>FBB::ReadLineBuf</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>ReadLineBuf::Expansion expansion() const</b>: <br/> The status of the history expansion after retrieving a line from the terminal is returned. Its value is determined after each line retrieved from the terminal. If no history expansion is requested it returns <i>Expansion::ERROR</i>.</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;expansionError() const</b>: <br/> A short textual description of the nature of the error when <i>expansion</i> returns <i>Expansion::ERROR</i> is returned. If no history expansion is requested an empty string is returned.</dd> 
<dt>o</dt> 
<dd><b>bool setExpansion(Type type)</b>: <br/> History expansion can be activated or stopped using this member. When history expansion is requested but the <b>ReadLineBuf</b> object maintains no history the function returns <i>false</i>. Otherwise it returns <i>true</i>.</dd> 
<dt>o</dt> 
<dd><b>void setPrompt(std::string const &amp;prompt = &quot;&quot;)</b>: <br/> The prompt that is displayed in front of the next line read from the terminal can be modified by this member. When called without arguments no prompt will be displayed. <i>setPrompt</i> can be called while input lines are being received. The new prompt will be active after the current line has been read from the terminal.</dd> 
<dt>o</dt> 
<dd><b>bool useTimestamps(std::string (*timestamp)() = 0)</b>: <br/> When initialized with the address of a function returning a <i>std::string</i> the entered commands will be given a timestamp equal to the text returned by the function pointed to by <i>timestamp</i>. The timestamps can be retrieved using the <b>ReadLineHistory</b>(3) object. By default or after passing an explicit 0-pointer to <i>useTimestamps</i> no timestamps are stored. The value <i>false</i> is returned when no history is kept, otherwise <i>true</i> is returned.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;istream&gt;
#include &lt;cstdio&gt;
#include &lt;sstream&gt;
#include &lt;iomanip&gt;
#include &lt;bobcat/readlinebuf&gt;
using namespace std;
using namespace FBB;
int main()
{
    ReadLineBuf &amp;readlineBuf =
            ReadLineBuf::initialize(&quot;&quot;, 10, ReadLineBuf::EXPAND_HISTORY);
    istream in(&amp;readlineBuf);
    size_t count = 0;
    string line;
    while (true)
    {
        ostringstream prompt;
        prompt &lt;&lt; setw(2) &lt;&lt; ++count &lt;&lt; &quot;: &quot;;
        readlineBuf.setPrompt(prompt.str());
        if (!getline(in, line))          // uses the last-set prompt
            break;
        cout &lt;&lt; &quot;Retrieved: &quot; &lt;&lt; line &lt;&lt; &quot;\n&quot;
                &quot;Expansion status: &quot;;
        switch (readlineBuf.expansion())
        {
            case ReadLineBuf::ERROR:
                cout &lt;&lt; &quot;ERROR: &quot; &lt;&lt; readlineBuf.expansionError() &lt;&lt; ’\n’;
            break;
            case ReadLineBuf::NO_EXPANSION:
                cout &lt;&lt; &quot;no expansion performed\n&quot;;
            break;
            case ReadLineBuf::DONT_EXEC:
                cout &lt;&lt; &quot;don’t execute the expanded line\n&quot;;
            break;
            case ReadLineBuf::EXPANDED:
                cout &lt;&lt; &quot;expansion successfully performed\n&quot;;
            break;
        }
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/readlinebuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3), <b>readlinehistory</b>(3bobcat), <b>readlinestream</b>(3bobcat)</p> <h2>BUGS</h2>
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
