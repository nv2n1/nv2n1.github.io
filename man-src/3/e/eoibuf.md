---
title: "eoibuf(3)"
name: "eoibuf"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eoibuf/"
description: "FBB::EoiBuf – std::streambuf class offering an eoi manipulator"
---

<p>FBB::EoiBuf – std::streambuf class offering an eoi manipulator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/eoibuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The class <i>EoiBuf</i> inherits from <i>Eoi</i> and may therefore be used as a base class of classes specializing <i>std::streambuf</i>. It also provides a configurable character buffer for storing characters received from their devices. Often, when deriving classes from <i>std::streambuf</i> the derived classes must implement storage to and retrieval from a character buffer. By deriving from <i>EoiBuf</i> buffer-handling is automatically provided: it contains a (resizable) character buffer, and offers a <i>setp</i> member as well as a <i>setg</i> member that can be used to specify the index rage of the buffer from which extractions receive characters. Also, when overriding its base class’s <i>eoi_</i> member it can be used to signal the end of input inserted into <i>std::ostream</i> classes using <i>EoiBuf</i> objects as <i>std::streambuf</i> objects.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>FBB::Eoi</i> (and thus from: <i>std::streambuf</i>)</p> <h2>PROTECTED CONSTRUCTOR</h2>
<p>Analogously to <i>std::streambuf</i> only protected constructors are available.</p>
<dl> 
<dt>o</dt> 
<dd><b>EoiBuf()</b>: <br/> The default constructor initializes an empty buffer.</dd> 
<dt>o</dt> 
<dd><b>EoiBuf(size_t size)</b>: <br/> This initializes an empty buffer of a predefined size of <i>size</i> characters .  </dd>
</dl>
<p>Note that there’s no inherent limit to the size of the internal buffer: its size can always be enlarged or reduced.</p>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>PROTECTED MEMBER FUNCTIONS</h2>
<p>All members of <i>std:streambuf</i> and <i>Eoi</i> are available, as <b>FBB::EoiBuf</b> inherits from these classes.</p>
<dl> 
<dt>o</dt> 
<dd><b>std::string &amp;buffer()</b>: <br/> A reference to the internal buffer is returned;</dd> 
<dt>o</dt> 
<dd><b>size_t bufSize() const</b>: <br/> The length (size) of the internal buffer is returned;</dd> 
<dt>o</dt> 
<dd><b>void resize(size_t size)</b>: <br/> The size of the internal buffer is changed to <i>size</i> characters;</dd> 
<dt>o</dt> 
<dd><b>void setg(unsigned next, unsigned beyond)</b>: <br/> The <i>streambuf::eback</i> member returns the address of the internal buffer’s first character, <i>streambuf::gptr</i> returns the address of the internal buffer’s <i>next</i> character, <i>streambuf::egptr</i> returns the the address of the internal buffer’s <i>beyond</i> character;</dd> 
<dt>o</dt> 
<dd><b>void setp()</b>: <br/> The <i>streambuf::pbase</i> and <i>pptr</i> members return the address of the internal buffer’s first character, <i>streambuf::epptr</i> returns the address immediately beyond the internal buffer’s last character;</dd> 
<dt>o</dt> 
<dd><b>unsigned char *ucharPtr()</b>: <br/> The address of the first character of the internal buffer is returned as a pointer to an unsigned character;</dd> 
<dt>o</dt> 
<dd><b>unsigned char const *ucharPtr() const</b>: <br/> Same as the previous member, but this time the address of the first character of the internal buffer is returned as a pointer to an immutable unsigned character.  </dd>
</dl> <h2>PROTECTED STATIC MEMBER FUNCTIONS</h2>
<p>The following two static members are provided as convenient functions for derived classes to convert the address of the first character of <i>std::string</i> objects to pointers to unsigned characters:</p>
<dl> 
<dt>o</dt> 
<dd><b>unsigned char *ucharPtr(std::string &amp;str)</b>: <br/> The address of the first character of <i>str</i> is returned as a pointer to an unsigned character;</dd> 
<dt>o</dt> 
<dd><b>unsigned char const *ucharPtr(std::string const &amp;str) const</b>: <br/> Same as the previous member, but this time the address of the first character of <i>str</i> is returned as a pointer to an immutable unsigned character.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following two functions are defined in the (internally used only) class <i>FBB::OSymCryptBase</i>, which is the base class of <b>osymcryptstreambuf</b>(3bobcat).</p>
<dl> 
<dt>o</dt> 
<dd><i>evpUpdate</i> updates the ongoing encryption or decryption, e.g., using the openssl function <i>EVP_EncryptUpdate</i>, using <i>ucharPtr</i> to access characters currently in <i>EoiBuf’s</i> buffer:</dd> 
 
<dd> <pre>#include &quot;osymcryptbase.ih&quot;
void OSymCryptBase::evpUpdate()
{
    size_t inBufRead = pptr() - pbase();    // # read chars
    checkOutBufSize(inBufRead);
    int nOutputChars;
    if (not ((*d_evpUpdate)(                // en/decrypt the bytes in d_inBuf
            ctx(),
            uOutBuf(), &amp;nOutputChars,
            ucharPtr(), inBufRead
        ))
    )
        throw Exception{} &lt;&lt; &quot;EVP_{En,De}cryptUpdate failed&quot;;
    d_outStream.write(outBuf(), nOutputChars);      // write the processed
                                                    // chars to d_outSteam
    setp();
}
    </pre>  </dd> 
<dt>o</dt> 
<dd><i>eoi_</i> overrides <i>FBB::Eoi::eoi_()</i> function, preventing new information from being inserted into the <i>FBB::OSymCryptBase</i> object (and thus from being inserted into its <i>FBB::OSymCryptStreambuf</i> derived class):</dd> 
 
<dd> <pre>#include &quot;osymcryptbase.ih&quot;
void OSymCryptBase::eoi_()
{
    if (d_eoi)
        return;
    evpUpdate();                // process available chars in the input
    d_eoi = true;
    resize(0);                  // clear the input buffer
    evpUpdate();                // update an empty buffer
}
    </pre>   </dd>
</dl> <h2>FILES</h2>
<p><i>bobcat/eoibuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>eoi</b>(3bobcat)</p> <h2>BUGS</h2>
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
