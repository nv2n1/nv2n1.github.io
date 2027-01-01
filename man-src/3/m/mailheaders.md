---
title: "mailheaders(3)"
name: "mailheaders"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mailheaders/"
description: "FBB::MailHeaders – Handles SMTP Mail Headers"
---

<p>FBB::MailHeaders – Handles SMTP Mail Headers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/mailheaders&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::MailHeaders</b> objects extract header lines from e-mail. Reading stops at (and including) the first blank line, which becomes the last element of the <b>FBB::MailHeaders</b> object, interpreted as a <b>vector</b>. The actual e-mail content is therefore left unread on the file containing the e-mail.</p>
<p>Each line stored in a <b>MailHeaders</b> object represents a complete header line. Headers continuing over multiple input lines are concatenated to a single line retrievable from <b>MailHeaders</b> objects, separated from each other by <i>’\n’</i> (newline) characters. The last line to join a multi-line header is not terminated by a newline character.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUMERATIONS</h2>
<p>The following enumerations and enumeration values can be used with the class <b>FBB::MailHeaders</b>:</p>
<p><b>enum Mode</b> <br/> This enumeration defines two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>READ</b>: <br/> When this value is specified at construction time, e-mail is immediately read by the constructor.</dd> 
<dt>o</dt> 
<dd><b>DONT_READ</b>: <br/> When this value is specified at construction time, e-mail is read using the <i>read</i> member (see below).  </dd>
</dl>
<p><b>enum Match</b> <br/> This enumeration defines the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>FULL</b>: <br/> Used by <i>setHeaderIterator</i> (see below) to indicate that the headers must exactly match a specified header name.</dd> 
<dt>o</dt> 
<dd><b>INITIAL</b>: <br/> Used by <i>setHeaderIterator</i> (see below) to indicate that the initial part of the headers must match the specified header text.</dd> 
<dt>o</dt> 
<dd><b>PARTIAL</b>: <br/> Used by <i>setHeaderIterator</i> (see below) to indicate that the headers must contain the specified header text.</dd> 
<dt>o</dt> 
<dd><b>CASE_FULL</b>: <br/> Used by <i>setHeaderIterator</i> (see below) to indicate that the headers must exactly match a specified header name. The matching is performed case insensititvely.</dd> 
<dt>o</dt> 
<dd><b>CASE_INITIAL</b>: <br/> Used by <i>setHeaderIterator</i> (see below) to indicate that the initial part of the headers must match the specified header text. The matching is performed case insensititvely.</dd> 
<dt>o</dt> 
<dd><b>CASE_PARTIAL</b>: <br/> Used by <i>setHeaderIterator</i> (see below) to indicate that the headers must contain the specified header text. The matching is performed case insensititvely.  </dd>
</dl> <h2>NESTED TYPES</h2>
<p>The class <i>MailHeaders</i> defines the following types:</p>
<dl> 
<dt>o</dt> 
<dd><b>const_iterator</b>: <br/> An input iterator returned by <i>begin</i> and <i>end</i> (see below)</dd> 
<dt>o</dt> 
<dd><b>const_reverse_iterator</b>: <br/> An reverse input iterator returned by the members <i>rbegin</i> and <i>rend</i> (see below)</dd> 
<dt>o</dt> 
<dd><b>const_hdr_iterator</b>: <br/> An input iterator returned by the members <i>beginh</i> and <i>endh</i> (see below)</dd> 
<dt>o</dt> 
<dd><b>const_reverse_hdr_iterator</b>: <br/> An reverse input iterator returned by the members <i>rbeginh</i> and <i>rendh</i> (see below) Objects of these two iterator types point to header lines. Their dereferenced type is <i>std::string</i>.</dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>MailHeaders(std::istream &amp;in, Mode mode = READ)</b>: <br/> This constructor defines the file containing the e-mail to be processed. The second parameter is by default <b>MailHeaders::READ</b>, causing the object to start reading the e-mail immediately. If set to <b>MailHeaders::DONT_READ</b>, the e-mail is not read. In that case the member <i>read</i> can be called to process the e-mail later.  </dd>
</dl>
<p>The move constructor and move assignment operator is available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;operator[](size_t idx) const</b>: <br/> Returns the <i>idx</i>-th header line  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>const_iterator begin() const</b>: <br/> Returns an iterator to the first line of the mail headers.</dd> 
<dt>o</dt> 
<dd><b>const_hdr_iterator beginh() const</b>: <br/> Returns the begin-iterator corresponding to the first header selected by the <i>setHeaderIterator</i> member.</dd> 
<dt>o</dt> 
<dd><b>const_iterator end() const</b>: <br/> Returns an iterator beyond the last line of the mail headers.</dd> 
<dt>o</dt> 
<dd><b>const_hdr_iterator endh() const</b>: <br/> Returns the end-iterator matching <i>beginh</i>. Note that the member function’s name ends in <i>h</i>, to distinguish it from the <i>vector&lt;string&gt;::end</i> member.</dd> 
<dt>o</dt> 
<dd><b>const_reverse_iterator rbegin() const</b>: <br/> Returns an iterator to the last line of the mail headers.</dd> 
<dt>o</dt> 
<dd><b>const_reverse_hdr_iterator rbeginh() const</b>: <br/> Returns the reversed begin-iterator corresponding to the last header selected by the <i>setHeaderIterator</i> member.</dd> 
<dt>o</dt> 
<dd><b>void read()</b>: <br/> Reads the mail-headers from the file passed to the <b>FBB::MailHeaders</b> object’s constructor. An <b>FBB::Exception</b> object is thrown if the mailheaders were already read or if the file is incomplete (i.e., the (obligatory) blank line wasn’t found).</dd> 
<dt>o</dt> 
<dd><b>const_iterator rend() const</b>: <br/> Returns an iterator before the first line of the mail headers.</dd> 
<dt>o</dt> 
<dd><b>const_reverse_hdr_iterator rendh() const</b>: <br/> Returns the reversed end-iterator matching <i>rbeginh</i>.</dd> 
<dt>o</dt> 
<dd><b>void setHeaderIterator(char const *header, Match match = FULL)</b>: <br/> Sets the header-iterators to the specified <i>header</i>. The parameter <i>match</i> defines the match-type to use when selecting headers. The default <b>FBB::MailHeaders::FULL</b>, indicates that the text provided in <i>header</i> must match exactly an e-mail header. <br/> When matching headers the colon terminating the header is <i>not</i> considered and should therefore <i>not</i> be specified by <i>setHeaderIterator</i>. <br/> Alternative matching strategies are used when other values of the enumeration <b>FBB::Match</b> are specified. <br/> The member <i>setHeaderIterator</i> <i>must</i> have been called at least once or the members <i>beginh</i> and <i>rendh</i> will throw an <b>FBB::Exception</b> exception. An <b>FBB::Exception</b> exception is also thrown if <i>setHeaderIterator</i> is called when no mail headers are available.</dd> 
<dt>o</dt> 
<dd><b>size_t size() const</b>: <br/> Returns the number of header lines  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The following example shows the normal use of these members:</p>
<pre>                // create a MailHeader object
    MailHeaders mh(cin, MailHeaders::DONT_READ);
    try
    {           // read the headers
        mh.read();
    }
    catch (Exception &amp;err)
    {
        cout &lt;&lt; err.what() &lt;&lt; endl;
    }
    cout &lt;&lt; &quot;There are &quot; &lt;&lt; mh.size() &lt;&lt; &quot; header lines\n&quot;;
                // look for the Received: headers
    mh.setHeaderIterator(&quot;Received&quot;);
                // show the Received headers
    copy(mh.beginh(), mh.endh(),
            ostream_iterator&lt;std::string const&gt;(cout, &quot;\n&quot;));
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/mailheaders</i> - defines the class interface</p> <h2>SEE ALSO</h2>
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
