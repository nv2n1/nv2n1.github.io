---
title: "configfile(3)"
name: "configfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-configfile/"
description: "FBB::ConfigFile – A class processing standard unix-like configuration files"
---

<p>FBB::ConfigFile – A class processing standard unix-like configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/configfile&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>This class is deprecated: the class <b>FBB::Config</b> (cf. <b><a href="/docs/linux/man/3-config/">config</a></b>(3bobcat)) should be used instead.</p>
<p><b>ConfigFile</b> objects read standard <i>unix</i>-style configuration files. Lines are stored with initial white-space (blanks and tabs) removed. If a line ends in \, then the next line (initial white-space removed) is appended to the current line.</p>
<p>If the <i>rmComment</i> flag is set to <i>true</i> blanks lines and information on lines from the first <i>#</i> are removed. If the comment character (<i>#</i>) is prefixed by a backslash (i.e., <i>\#</i>) it is not considered comment, but replaced by a single <i>#</i> character. Likewise, if the <i>rmComment</i> flag was set two consecutive backslash characters are replaced by a single backslash character, In the retrieved configuration information it appears as a single <i>#</i> character. If the configuration file should contain <i>\#</i> write <i>\\#</i>, this results in replacing <i>\#</i> by <i>#</i>, leaving <i>\#</i>.</p>
<p>All non-empty lines of the configuration file (when comment is ignored comment is not considered to be line-content) are stored in the <b>ConfigFile</b> object. When line indices should be stored the (0-based) line indices of lines are available as well.</p>
<p>At construction time comment handling (keep comment / remove comment), case-sensitive searching (sensitive / insensitive) and index storage (store / don’t store) can be specified.</p>
<p>It can’t be modified using the <i>open</i> member, but overloaded assignment is supported and comment and letter case handling can be modified by set-members.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUMERATIONS</h2>
<p>The following enumerations are defined by the class <b>ConfigFile</b>:</p>
<dl> 
<dt>o</dt> 
<dd><b>Comment</b>: <br/> This enumeration has two values: <br/> <b>ConfigFile::KeepComment</b> is used to indicate that comment on lines must be kept; <br/> <b>ConfigFile::RemoveComment</b> is used to indicate that comment on lines must be removed;</dd> 
<dt>o</dt> 
<dd><b>SearchCasing</b>: <br/> This enumeration also has two values: <br/> <b>ConfigFile::SearchCaseSensitive</b> is used to do case sensitive searches for targets; <br/> <b>ConfigFile::SearchCaseInsensitive</b> is used to do case insensitive searches for targets.</dd> 
<dt>o</dt> 
<dd><b>Indices</b>: <br/> This enumeration also has two values: <br/> <b>ConfigFile::IgnoreIndices</b> when used, the line numbers of the original configuration file are not available; <br/> <b>ConfigFile::StoreIndices</b> when used, the line numbers of the original configuration file are also available;  </dd>
</dl> <h2>TYPES</h2>
<p>The following types are defined by the class <i>ConfigFile</i>:</p>
<dl> 
<dt>o</dt> 
<dd><b>const_iterator</b>: <br/> a <i>const_iterator</i> is an iterator pointing to a line (<i>std::string</i>) of the configuration file;</dd> 
<dt>o</dt> 
<dd><b>const_RE_iterator</b>: <br/> a <i>const_RE_iterator</i> is an iterator pointing to lines matching a regular expression. It supports the following operations:</dd> 
<dt>o</dt> 
<dd><i>const_RE_iterator &amp;operator++()</i>: the prefix increment operator increments the iterator to point to the next line in the configuration file matching the iterator’s regular expression;</dd> 
<dt>o</dt> 
<dd><i>std::string const &amp;operator*()</i>: the dereferencing operator returns the line of the configuration file the iterator refers to;</dd> 
<dt>o</dt> 
<dd><i>std::string const *operator-&gt;()</i>: the pointer operator returns the address of the line of the configuration file the iterator refers to; <i>const_RE_iterator</i>s can be compared for (in)equality and they can be copy-constructed; <i>const_RE_iterator</i> objects are returned by the <i>ConfigFile::beginEndRE</i> member and cannot otherwise be constructed.</dd> 
 
<dd>When two <i>const_RE_iterator</i> objects are subtracted the number of lines matching their regular expression is returned. E.g., (see below for a description of the functions used in the next example): <pre>    ConfigFile cf(...)
    auto iters = cf.beginEndRE(&quot;^hello&quot;);
    cout &lt;&lt; &quot;There are &quot; &lt;&lt; (iters.second - iters.first) &lt;&lt;
            &quot; lines starting with hello\n&quot;;
        </pre> The two <i>const_RE_iterator</i> objects should refer to the same regular expression. The provided example illustrates how this is realized using <i>beginEndRE</i>.</dd> 
 
<dd><i>FBB::Pattern</i> is used to perform the regular expression pattern matching.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>ConfigFile(Comment cType = KeepComment, SearchCasing sType =</b> <b>SearchCaseSensitive, Indices iType = IgnoreIndices)</b>: <br/> This constructor is used to create an empty <b>ConfigFile</b> object. It is not associated with an input stream: the <i>open</i> member can be used for that. The parameters can be used to specify specific handling of comment, letter-casing and storage of line numbers in the original configuration file.</dd> 
<dt>o</dt> 
<dd><b>ConfigFile(std::string const &amp;fname, Comment cType = KeepComment,</b> <b>SearchCasing sType = SearchCaseSensitive,</b> <b>Indices iType = IgnoreIndices)</b>: <br/> This constructor is used to create a <b>ConfigFile</b> object, which is filled with the information from a file whose name is provided as the constructor’s first argument. The other parameters are used as described with the first constructor. It throws an <i>FBB::Exception</i> exception if the file could not be opened.  </dd>
</dl>
<p>The copy and move constructors and assignment operators are available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;operator[](size_t idx) const</b>: <br/> This member returns the (0-based) <i>idx</i>-th line of the configuration file.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>ConfigFile::const_iterator begin() const</b>: <br/> This member returns a <i>const_iterator</i> to the first line of the configuration file.</dd> 
<dt>o</dt> 
<dd><b>ConfigFile::const_iterator end() const</b>: <br/> This member returns a <i>const_iterator</i> pointing beyond the last line of the configuration file.</dd> 
<dt>o</dt> 
<dd><b>std::pair&lt;ConfigFile::const_RE_iterator, ConfigFile::const_RE_iterator&gt;</b> <b>beginEndRE(std::string const &amp;target) const</b>: <br/> A pair of <i>const_RE_iterators</i> is returned. The <i>first</i> field of the pair is a <i>const</i> iterator to the first element (i.e., line) of the <b>ConfigFile</b> object in which the regular expression <i>target</i> is found.</dd> 
 
<dd>The <i>second</i> field is a <i>const</i> iterator marking the end of the series of lines started at the the first line matching the regular expression specified by <i>target</i>.</dd> 
 
<dd>If the <i>RemoveComment</i> flag was specified, then comment-text is not searched. The iterator returned in the pair’s <i>first</i> field can be incremented until the iteratr returned in the pair’s <i>second</i> field is reached; all iterators (unequal the iterator in <i>second</i>) point to lines matching the specified regular expression.</dd> 
 
<dd>The iterator’s increment operator searches the next line matching the specified regular expression.</dd> 
 
<dd>Although the difference between two <i>const_RE_iterators</i> can be computed it is a relatively expensive operation. The difference is obtained by performing repeated regular expression matchings rather than the mere algebraic subtraction of pointer values. If the difference cannot be computed <i>std::numeric_limits&lt;size_t&gt;::max()</i> is returned.</dd> 
 
<dd>This member also interprets the <i>SearchCasing</i> flag.</dd> 
<dt>o</dt> 
<dd><b>std::pair&lt;ConfigFile::const_RE_iterator, ConfigFile::const_RE_iterator&gt;</b> <b>beginEndRE() const</b>: <br/> A pair of <i>const_RE_iterators</i> is returned, both marking the end of a regular expression search.</dd> 
<dt>o</dt> 
<dd><b>ConfigFile::const_iterator find(std::string const &amp;target) const</b>: <br/> This member returns an iterator to the first element (i.e., line) of the <i>FBB::ConfigFile</i> object in which <i>target</i> is found. Note that <i>target</i> may appear anywhere within a line. If the <i>RemoveComment</i> flag was specified, then comment-text is not searched. Use the <i>end</i> member to determine the end-iterator. It is not guaranteed that all lines between the returned iterator and <i>end</i> contain <i>target</i>. This member also interprets the <i>SearchCasing</i> flag.</dd> 
<dt>o</dt> 
<dd><b>std::string findKey(std::string const &amp;keyPattern,</b> <b>size_t count = 1) const</b>: <br/> This member can be used to retrieve information from lines having the general pattern `<i>keyPattern value</i>’. Initial and trailing white space on lines are ignored. <i>keyPattern</i> itself should not contain initial or trailing white space. At least one white space character must appear between <i>keyPattern</i> and <i>value</i>. If at least <i>count</i> lines were found matching <i>keyPattern value</i> then this member returns the first sequence of non white space characters following <i>keyPattern</i> after matching <i>count</i> lines matching <i>keyPattern value</i> (i.e., `<i>value</i>’ is returned). If <i>value</i> is empty or if fewer than <i>count</i> lines match <i>keyPattern</i> an empty string is returned. An <i>FBB::Exception</i> exception is thrown if <i>count</i> equals 0.</dd> 
<dt>o</dt> 
<dd><b>std::string findKeyTail(std::string const &amp;keyPattern,</b> <b>size_t count = 1) const</b>: <br/> This member can be used to retrieve information from lines having the general pattern `<i>keyPattern value</i>’, merely followed by white space. Initial and trailing white space on lines are ignored. <i>keyPattern</i> itself should not contain initial or trailing white space. At least one white space character must appear between <i>keyPattern</i> and <i>value</i>. If at least <i>count</i> lines were found matching <i>keyPattern value</i> then this member returns the information beyond <i>keyPattern</i> after matching <i>count</i> lines matching <i>keyPattern</i> (i.e., `<i>value</i>’ is returned). This function differs from <i>findKey</i> in that all information trailing <i>keyPattern</i> is returned in <i>value</i>. If <i>value</i> is empty or if fewer than <i>count</i> lines match <i>keyPattern</i> an empty string is returned. An <i>FBB::Exception</i> exception is thrown if <i>count</i> equals 0.</dd> 
<dt>o</dt> 
<dd><b>ConfigFile::const_iterator findRE(std::string const &amp;target) const</b>: <br/> This member returns an iterator to the first line of the <b>ConfigFile</b> object matching the regular expression <i>target</i>. After calling this function <i>beginEndRE</i> returns an iterator pair whose <i>first</i> field is an iterator to the same line and whose <i>second</i> field is the end-iterator for lines matching <i>target</i>. If the <i>RemoveComment</i> flag was specified, then comment-text is not searched. The inherited <i>end</i> member can be used to determine the end-iterator. It is not guaranteed that all lines between the returned iterator and <i>end</i> also contain <i>target</i>.</dd> 
<dt>o</dt> 
<dd><b>size_t index(size_t idx) const</b>: <br/> This function should only be used when the parameter <i>StoreIndices</i> was specified at construction time. In that case it returns the original 0-based line index in the configuration file associated with the <i>idx</i> (0-based) index in the current <i>Configuration</i> object.</dd> 
<dt>o</dt> 
<dd><b>size_t index(const_iterator const &amp;iter) const</b>: <br/> This function should only be used when the parameter <i>StoreIndices</i> was specified at construction time. In that case it returns the original 0-based line index in the configuration file associated with the configuration line in the current <i>Configuration</i> object pointed to by <i>iter</i>. This may also be an (incremented version of the) iterator returned by the member <i>findRE</i>.</dd> 
<dt>o</dt> 
<dd><b>void open(std::string const &amp;fname)</b>: <br/> This member reads the configuration file having name <i>fname</i>. It redefines the current content of the <b>ConfigFile</b> object, destroying any information previously stored in it. The configuration file is read according to the latest setting of the comment-flag. It throws an <i>FBB::Exception</i> exception if the file cannot be opened.</dd> 
 
<dd>This member clears previously available information and reinitializes the object with information read from the new file.</dd> 
<dt>o</dt> 
<dd><b>void setCommentHandling(Comment type)</b>: <br/> This member can be used to change the comment-handling type originally set by the constructor, or set by earlier calls of this function. When called it won’t affect the current content of the <b>ConfigFile</b> object, but new calls of its <i>open</i> member reads the configuration file according to the last setting of the comment flag.</dd> 
<dt>o</dt> 
<dd><b>void setSearchCasing(SearchCasing type)</b>: <br/> This member can be used to change the handling of the letter-casing originally set by the constructor, or set by earlier calls of this function. When called it won’t affect the current content of the <b>ConfigFile</b> object, but new calls of its <i>open</i> member reads the configuration file according to the last setting of the letter-casing flag.</dd> 
<dt>o</dt> 
<dd><b>size_t size() const</b>: <br/> This member returns the number of lines in the configuration file.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Assume the configuration file is called <i>config.rc</i> and contains the following lines:</p>

<pre># this is ignored
noline: this one too
line: this is found
this is not a line containing line: at the beginning of the line
line: this one is
    line: what about this one? it’s extending over multiple lines
and there may, of course, be more lines in this file
    </pre>

<p>The following program may be compiled and run as <i>a.out config.rc</i>:</p>
<pre>#include &lt;iostream&gt;
#include &lt;iterator&gt;
#include &lt;algorithm&gt;
#include &lt;string&gt;
#include &lt;bobcat/configfile&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    ConfigFile cf(argv[1]);
    cout &lt;&lt; *cf.find(&quot;this one&quot;) &lt;&lt; ’\n’; // find text within a line
                                         // find all lines matching
    auto [begin, end] = cv.beginEndRE(&quot;^line:&quot;); // `^line:’
    copy(begin, end, ostream_iterator&lt;string&gt;(cout, &quot;\n&quot;));
}
    </pre>

<p>Producing the output:</p>
<pre>noline: this one too
line: this is found
line: this one is
line: what about this one? it’s extending over multiple lines
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/configfile</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>argconfig</b>(3bobcat), <b>bobcat</b>(7), <b><a href="/docs/linux/man/3-config/">config</a></b>(3bobcat) <b>exception</b>(3bobcat), <b><a href="/docs/linux/man/3-pattern/">pattern</a></b>(3bobcat)</p> <h2>BUGS</h2>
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
