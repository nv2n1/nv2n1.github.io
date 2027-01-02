---
title: "mandoc(3)"
name: "mandoc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mandoc/"
description: "mandoc, deroff, mparse_alloc, mparse_copy, mparse_free, mparse_open, mparse_readfd, mparse_reset, mparse_result – mandoc macro compiler library"
---

<p><code>mandoc</code>, <code>deroff</code>, <code>mparse_alloc</code>, <code>mparse_copy</code>, <code>mparse_free</code>, <code>mparse_open</code>, <code>mparse_readfd</code>, <code>mparse_reset</code>, <code>mparse_result</code> – mandoc macro compiler library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;stdio.h&gt;
#include &lt;mandoc.h&gt;
#define ASCII_NBRSP
#define ASCII_HYPH
#define ASCII_BREAK
struct mparse *
mparse_alloc(int options, enum mandoc_os oe_e, char *os_s);
void
mparse_free(struct mparse *parse);
void
mparse_copy(const struct mparse *parse);
int
mparse_open(struct mparse *parse, const char *fname);
void
mparse_readfd(struct mparse *parse, int fd, const char *fname);
void
mparse_reset(struct mparse *parse);
struct roff_meta *
mparse_result(struct mparse *parse);
#include &lt;roff.h&gt;
void
deroff(char **dest, const struct roff_node *node);
#include &lt;sys/types.h&gt;
#include &lt;mandoc.h&gt;
#include &lt;mdoc.h&gt;
extern const char * const * mdoc_argnames;
extern const char * const * mdoc_macronames;
#include &lt;sys/types.h&gt;
#include &lt;mandoc.h&gt;
#include &lt;man.h&gt;
extern const char * const * man_macronames;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mandoc</code> library parses a UNIX manual into an abstract syntax tree (AST). UNIX manuals are composed of <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) or <a href="/docs/linux/man/7-man/">man</a>(7), and may be mixed with <a href="/docs/linux/man/7-roff/">roff</a>(7), tbl(7), and eqn(7) invocations.</p>
<p>The following describes a general parse sequence:</p>
<ol> <li>initiate a parsing sequence with mchars_alloc(3) and <code>mparse_alloc</code>();</li> <li>open a file with <a href="/docs/linux/man/2-open/">open</a>(2) or <code>mparse_open</code>();</li> <li>parse it with <code>mparse_readfd</code>();</li> <li>close it with <a href="/docs/linux/man/2-close/">close</a>(2);</li> <li>retrieve the syntax tree with <code>mparse_result</code>();</li> <li>if information about the validity of the input is needed, fetch it with <code>mparse_updaterc</code>();</li> <li>iterate over parse nodes with starting from the <var>first</var> member of the returned <var>struct roff_meta</var>;</li> <li>free all allocated memory with <code>mparse_free</code>() and mchars_free(3), or invoke <code>mparse_reset</code>() and go back to step 2 to parse new files.</li>
</ol> <h2>REFERENCE</h2>
<p>This section documents the functions, types, and variables available via <code>&lt;mandoc.h&gt;</code>, with the exception of those documented in mandoc_escape(3) and mchars_alloc(3).</p> <h3>Types</h3>
<dl> 
<dt><var>enum mandocerr</var></dt> 
<dd>An error or warning message during parsing.</dd> 
<dt><var>enum mandoclevel</var></dt> 
<dd>A classification of an <var>enum mandocerr</var> as regards system operation. See the DIAGNOSTICS section in <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) regarding the meanings of the levels.</dd> 
<dt><var>struct mparse</var></dt> 
<dd>An opaque pointer to a running parse sequence. Created with <code>mparse_alloc</code>() and freed with <code>mparse_free</code>(). This may be used across parsed input if <code>mparse_reset</code>() is called between parses.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><code>deroff</code>()</dt> 
<dd>Obtain a text-only representation of a <var>struct roff_node</var>, including text contained in its child nodes. To be used on children of the <var>first</var> member of <var>struct roff_meta</var>. When it is no longer needed, the pointer returned from <code>deroff</code>() can be passed to <a href="/docs/linux/man/3-free/">free</a>(3).</dd> 
<dt><code>mparse_alloc</code>()</dt> 
<dd>Allocate a parser. The arguments have the following effect: <dl> 
<dt><var>options</var></dt> 
<dd>When the <code>MPARSE_MDOC</code> or <code>MPARSE_MAN</code> bit is set, only that parser is used. Otherwise, the document type is automatically detected. <p>When the <code>MPARSE_SO</code> bit is set, <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>so</code> file inclusion requests are always honoured. Otherwise, if the request is the only content in an input file, only the file name is remembered, to be returned in the <var>sodest</var> field of <var>struct roff_meta</var>.</p> <p>When the <code>MPARSE_QUICK</code> bit is set, parsing is aborted after the NAME section. This is for example useful in <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8) <code>-Q</code> to quickly build minimal databases.</p> <p>When the <code>MARSE_VALIDATE</code> bit is set, <code>mparse_result</code>() runs the validation functions before returning the syntax tree. This is almost always required, except in certain debugging scenarios, for example to dump unvalidated syntax trees.</p> </dd> 
<dt><var>os_e</var></dt> 
<dd>Operating system to check base system conventions for. If <code>MANDOC_OS_OTHER</code>, the system is automatically detected from <code>Os</code>, <code>-Ios</code>, or <a href="/docs/linux/man/3-uname/">uname</a>(3).</dd> 
<dt><var>os_s</var></dt> 
<dd>A default string for the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) <code>Os</code> macro, overriding the <code>OSNAME</code> preprocessor definition and the results of <a href="/docs/linux/man/3-uname/">uname</a>(3). Passing <code>NULL</code> sets no default.</dd> </dl> <p>The same parser may be used for multiple files so long as <code>mparse_reset</code>() is called between parses. <code>mparse_free</code>() must be called to free the memory allocated by this function. Declared in <code>&lt;mandoc.h&gt;</code>, implemented in read.c.</p> </dd> 
<dt><code>mparse_free</code>()</dt> 
<dd>Free all memory allocated by <code>mparse_alloc</code>(). Declared in <code>&lt;mandoc.h&gt;</code>, implemented in read.c.</dd> 
<dt><code>mparse_copy</code>()</dt> 
<dd>Dump a copy of the input to the standard output; used for <code>-man</code> <code>-T</code><code>man</code>. Declared in <code>&lt;mandoc.h&gt;</code>, implemented in read.c.</dd> 
<dt><code>mparse_open</code>()</dt> 
<dd>Open the file for reading. If that fails and <var>fname</var> does not already end in ‘<code>.gz</code>’, try again after appending ‘<code>.gz</code>’. Save the information whether the file is zipped or not. Return a file descriptor open for reading or -1 on failure. It can be passed to <code>mparse_readfd</code>() or used directly. Declared in <code>&lt;mandoc.h&gt;</code>, implemented in read.c.</dd> 
<dt><code>mparse_readfd</code>()</dt> 
<dd>Parse a file descriptor opened with <a href="/docs/linux/man/2-open/">open</a>(2) or <code>mparse_open</code>(). Pass the associated filename in <var>fname</var>. This function may be called multiple times with different parameters; however, <a href="/docs/linux/man/2-close/">close</a>(2) and <code>mparse_reset</code>() should be invoked between parses. Declared in <code>&lt;mandoc.h&gt;</code>, implemented in read.c.</dd> 
<dt><code>mparse_reset</code>()</dt> 
<dd>Reset a parser so that <code>mparse_readfd</code>() may be used again. Declared in <code>&lt;mandoc.h&gt;</code>, implemented in read.c.</dd> 
<dt><code>mparse_result</code>()</dt> 
<dd>Obtain the result of a parse. Declared in <code>&lt;mandoc.h&gt;</code>, implemented in read.c.</dd>
</dl> <h3>Variables</h3>
<dl> 
<dt><var>man_macronames</var></dt> 
<dd>The string representation of a <a href="/docs/linux/man/7-man/">man</a>(7) macro as indexed by <var>enum mant</var>.</dd> 
<dt><var>mdoc_argnames</var></dt> 
<dd>The string representation of an <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) macro argument as indexed by <var>enum mdocargt</var>.</dd> 
<dt><var>mdoc_macronames</var></dt> 
<dd>The string representation of an <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) macro as indexed by <var>enum mdoct</var>.</dd>
</dl> <h2>IMPLEMENTATION NOTES</h2>
<p>This section consists of structural documentation for <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) syntax trees and strings.</p> <h3>Man and Mdoc Strings</h3>
<p>Strings may be extracted from mdoc and man meta-data, or from text nodes (MDOC_TEXT and MAN_TEXT, respectively). These strings have special non-printing formatting cues embedded in the text itself, as well as <a href="/docs/linux/man/7-roff/">roff</a>(7) escapes preserved from input. Implementing systems will need to handle both situations to produce human-readable text. In general, strings may be assumed to consist of 7-bit ASCII characters.</p>
<p>The following non-printing characters may be embedded in text strings:</p>
<dl> 
<dt><code>ASCII_NBRSP</code></dt> 
<dd>A non-breaking space character.</dd> 
<dt><code>ASCII_HYPH</code></dt> 
<dd>A soft hyphen.</dd> 
<dt><code>ASCII_BREAK</code></dt> 
<dd>A breakable zero-width space.</dd>
</dl>
<p>Escape characters are also passed verbatim into text strings. An escape character is a sequence of characters beginning with the backslash (‘\’). To construct human-readable text, these should be intercepted with mandoc_escape(3) and converted with one the functions described in mchars_alloc(3).</p> <h3>Man Abstract Syntax Tree</h3>
<p>This AST is governed by the ontological rules dictated in <a href="/docs/linux/man/7-man/">man</a>(7) and derives its terminology accordingly.</p>
<p>The AST is composed of <var>struct roff_node</var> nodes with element, root and text types as declared by the <var>type</var> field. Each node also provides its parse point (the <var>line</var>, <var>pos</var>, and <var>sec</var> fields), its position in the tree (the <var>parent</var>, <var>child</var>, <var>next</var> and <var>prev</var> fields) and some type-specific data.</p>
<p>The tree itself is arranged according to the following normal form, where capitalised non-terminals represent nodes.</p>

<dl> 
<dt>ROOT</dt> 
<dd>← mnode+</dd> 
<dt>mnode</dt> 
<dd>← ELEMENT | TEXT | BLOCK</dd> 
<dt>BLOCK</dt> 
<dd>← HEAD BODY</dd> 
<dt>HEAD</dt> 
<dd>← mnode*</dd> 
<dt>BODY</dt> 
<dd>← mnode*</dd> 
<dt>ELEMENT</dt> 
<dd>← ELEMENT | TEXT*</dd> 
<dt>TEXT</dt> 
<dd>← [[:ascii:]]*</dd>
</dl>
<p>The only elements capable of nesting other elements are those with next-line scope as documented in <a href="/docs/linux/man/7-man/">man</a>(7).</p> <h3>Mdoc Abstract Syntax Tree</h3>
<p>This AST is governed by the ontological rules dictated in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and derives its terminology accordingly. &quot;In-line&quot; elements described in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) are described simply as &quot;elements&quot;.</p>
<p>The AST is composed of <var>struct roff_node</var> nodes with block, head, body, element, root and text types as declared by the <var>type</var> field. Each node also provides its parse point (the <var>line</var>, <var>pos</var>, and <var>sec</var> fields), its position in the tree (the <var>parent</var>, <var>child</var>, <var>last</var>, <var>next</var> and <var>prev</var> fields) and some type-specific data, in particular, for nodes generated from macros, the generating macro in the <var>tok</var> field.</p>
<p>The tree itself is arranged according to the following normal form, where capitalised non-terminals represent nodes.</p>

<dl> 
<dt>ROOT</dt> 
<dd>← mnode+</dd> 
<dt>mnode</dt> 
<dd>← BLOCK | ELEMENT | TEXT</dd> 
<dt>BLOCK</dt> 
<dd>← HEAD [TEXT] (BODY [TEXT])+ [TAIL [TEXT]]</dd> 
<dt>ELEMENT</dt> 
<dd>← TEXT*</dd> 
<dt>HEAD</dt> 
<dd>← mnode*</dd> 
<dt>BODY</dt> 
<dd>← mnode* [ENDBODY mnode*]</dd> 
<dt>TAIL</dt> 
<dd>← mnode*</dd> 
<dt>TEXT</dt> 
<dd>← [[:ascii:]]*</dd>
</dl>
<p>Of note are the TEXT nodes following the HEAD, BODY and TAIL nodes of the BLOCK production: these refer to punctuation marks. Furthermore, although a TEXT node will generally have a non-zero-length string, in the specific case of ‘.Bd -literal’, an empty line will produce a zero-length string. Multiple body parts are only found in invocations of ‘Bl -column’, where a new body introduces a new phrase.</p>
<p>The <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) syntax tree accommodates for broken block structures as well. The ENDBODY node is available to end the formatting associated with a given block before the physical end of that block. It has a non-null <var>end</var> field, is of the BODY <var>type</var>, has the same <var>tok</var> as the BLOCK it is ending, and has a <var>pending</var> field pointing to that BLOCK's BODY node. It is an indirect child of that BODY node and has no children of its own.</p>
<p>An ENDBODY node is generated when a block ends while one of its child blocks is still open, like in the following example:</p> <pre>.Ao ao
.Bo bo ac
.Ac bc
.Bc end</pre> <p>This example results in the following block structure:</p> <pre>BLOCK Ao
    HEAD Ao
    BODY Ao
        TEXT ao
        BLOCK Bo, pending -&gt; Ao
            HEAD Bo
            BODY Bo
                TEXT bo
                TEXT ac
                ENDBODY Ao, pending -&gt; Ao
                TEXT bc
TEXT end</pre> <p>Here, the formatting of the <code>Ao</code> block extends from TEXT ao to TEXT ac, while the formatting of the <code>Bo</code> block extends from TEXT bo to TEXT bc. It renders as follows in <code>-T</code><code>ascii</code> mode:</p>

<p><code>&lt;ao [bo ac&gt; bc] end</code></p>
<p>Support for badly-nested blocks is only provided for backward compatibility with some older <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) implementations. Using badly-nested blocks is <i>strongly discouraged</i>; for example, the <code>-T</code><code>html</code> front-end to <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) is unable to render them in any meaningful way. Furthermore, behaviour when encountering badly-nested blocks is not consistent across troff implementations, especially when using multiple levels of badly-nested blocks.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), man.cgi(3), mandoc_escape(3), mandoc_headers(3), mandoc_malloc(3), mansearch(3), mchars_alloc(3), tbl(3), eqn(7), <a href="/docs/linux/man/7-man/">man</a>(7), <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7), <a href="/docs/linux/man/7-roff/">roff</a>(7), tbl(7)</p> <h2>AUTHORS</h2>
<p>The <code>mandoc</code> library was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; and is maintained by Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p>
