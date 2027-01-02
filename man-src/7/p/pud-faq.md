---
title: "pud-faq(7)"
name: "pud-faq"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pud-faq/"
description: "pud-faq – faqs and facts about the Portable Unix Documentation FAQ authoring language."
---

<p>pud-faq – faqs and facts about the Portable Unix Documentation FAQ authoring language.</p>
<p>This document describes the Portable Unix Documentation (PUD) faq mini-language in the style of a FAQ. PUD-faq is built on top of the macro interpreter zoem. A PUD document is generally well-structured, relatively free of formatting statements, compact to write and easily extendable. It can be converted to both troff and html, for viewing in terminals and browsers. High quality Postscript and plain text formats can be derived from the troff output. Refer to <b>pud-man</b> for examples.</p> <h2>DESCRIPTION</h2><p>The PUD faq macros extend the PUD manual macros; a PUD faq document must import both man.zmm and faq.zmm. There are only a few additional faq macros in faq.zmm. The overall layout of a faq document is as follows:</p>

<pre>\import{man.zmm}
\import{faq.zmm}
\begin{pud::man}{
   {name}{pud-faq}
   {html_title}{The PUD faq mini-language FAQ}
   {author}{Stijn van Dongen}
   {section}{7}
}
\&quot;faq::preamble&quot;
\${html}{\&quot;man::maketoc&quot;}
\sec{toc}{TOC}
\&quot;faq::maketoc&quot;
\begin{faqsec}{{ref}{Labelx}{cap}{Captionx}}
   content
\end{faqsec}
\begin{faqsec}{{ref}{Labely}{cap}{Captiony}}
   content
\end{faqsec}
\end{pud::man}</pre>
<p>The PUD manual macros are documented in the <b>pud-man</b> manual page.</p>
<p>Create your FAQ according to the lay-out above and as described further below. Refer to <i>Question 2.3</i> for full-size examples.</p>
<p>Once you have written your FAQ, process it as follows.</p>

<pre>   zoem -i your-faq.azm -d html
   zoem -i your-faq.azm -d html
   zoem -i your-faq.azm -d roff -o your-faq.7
   zoem -i your-faq.azm -d roff -o your-faq.7</pre>
<p>This generates files your-faq.html and your-faq.7. Each device is run twice to be certain that references are found and linked.</p> <h2>RESOURCES</h2><p> <br/> <br/> • The <i>Zoem User Manual</i>. <br/> <br/> <br/> <br/> • The <b>pud-man</b> manual page. <br/>
</p> <h2>TOC</h2><p><b>1</b> <b>How do I create and link to questions and sections?</b> <br/> <b>1.1</b> How do I start a section? <br/> <b>1.2</b> How do I make a faq entry? <br/> <b>1.3</b> How do I link to a question? <br/> <b>1.4</b> How do I link to a section? <br/> <b>1.5</b> Is that not a whole lot of typing just for linking?</p>
<p><b>2</b> <b>Miscellaneous</b> <br/> <b>2.1</b> Is it really possible to have more than one section? <br/> <b>2.2</b> Is there an easy way to get back to the TOC? <br/> <b>2.3</b> Show me a real FAQ, not this nonsense. <br/> <b>2.4</b> I want to change the appearance of my FAQ. <br/> <b>2.5</b> Show me the source to this FAQ.</p> <h2>FAQ</h2><p> <br/> <b>How do I create and link to questions and sections?</b></p>
<p> <br/> <b>1.1</b> <b>How do I start a section?</b></p>
<p>You would for example type</p>

<pre>\begin{faqsec}{
   {ref}{kind}
   {cap}{How do I link to questions and sections?}
}</pre>
<p><b>1.2</b> <b>How do I make a faq entry?</b></p>
<p>You create an entry as follows:</p>

<pre>\faq{q_question}{How do I make a faq entry?}
   You create an entry as follows:
   ...</pre>
<p><b>1.3</b> <b>How do I link to a question?</b></p>

<pre>\car{Like this: linking to
\iref{q_qlink}{Question\~\refnumber{q_qlink}},
or a silly link to the \iref{q_qlink}{current question}.
Linking to \iref{s_basics}{Question\~\refnumber{q_slink}},
or a link to the \iref{q_slink}{next question}.}
\par{
Of course, you have to use wordings such that the
text still makes sense in the absence of links
(assuming you are intested in the troff version of
the FAQ you are writing), so normally you just refer to
\iref{q_slink}{Question\~\refnumber{q_slink}} and be done
with it.}</pre>
<p>Like this: linking to <i>Question 1.3</i>, or a silly link to the <i>current question</i>. Linking to <i>Question 1.4</i>, or a link to the <i>next question</i>.</p>
<p>Of course, you have to use wordings such that the text still makes sense in the absence of links (assuming you are intested in the troff version of the FAQ you are writing), so normally you just refer to <i>Question 1.4</i> and be done with it.</p>
<p><b>1.4</b> <b>How do I link to a section?</b></p>

<pre>\car{Like this: linking to
\iref{q_qlink}{Section\~\refnumber{s_basics}} and
linking to \iref{q_stupid}{Section\~\refnumber{s_stupid}}.}</pre>
<p>Like this: linking to <i>Section 1</i> and linking to <i>Section 2</i>.</p>
<p><b>1.5</b> <b>Is that not a whole lot of typing just for linking?</b></p>
<p>It sure is. Note the repeating elements though. Feel free to create your own shortcuts by using Zoem's macro facilities.</p>
<p> <br/> <b>Miscellaneous</b></p>
<p> <br/> <b>2.1</b> <b>Is it really possible to have more than one section?</b></p>
<p>QED</p>
<p><b>2.2</b> <b>Is there an easy way to get back to the TOC?</b></p>
<p>In the HTML version of the faq, one can click on the number to the left of the question; this will take you to the top of the TOC part pertaining to the section that question belongs to.</p>
<p><b>2.3</b> <b>Show me a real FAQ, not this nonsense.</b></p>
<p>The reason I began writing zoem and PUD was that I wanted decent (both HTML and troff) and easy to write documentation for my implementation of the MCL cluster algorithm.</p>
<p> <br/> <br/> • http://micans.org/mcl/src/mcl-latest/doc/mclfaq.azm <br/> <br/> <br/> <br/> • http://micans.org/mcl/src/mcl-latest/doc/mclfaq.html <br/> <br/> <br/> <br/> • http://micans.org/mcl/src/mcl-latest/doc/mclfaq.ps <br/>
</p>
<p><b>2.4</b> <b>I want to change the appearance of my FAQ.</b></p>
<p>Well, you need to make a copy of the faq macros and possibly the man macros, and hack those changes in. Zoem itself is very flexible, but the PUD faq macros are not, in this respect. They can be made so, if you wish. If you just want to change or add some style sheet rules for the HTML version, it will be quite easy. The same holds for changing font styles and possibly even spacing rules.</p>
<p><b>2.5</b> <b>Show me the source to this FAQ.</b></p>
<p>Search for pud-faq.azm in your install of zoem. Take note though that I played a few silly tricks in this FAQ, so the source looks more unreadable than your average FAQ. The FAQ pointed to in <i>Answer 2.3</i> gives a more realistic impression.</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p>The <b>pud-man</b> manual page, documenting the PUD manual language. The FAQ language imports the manual definitions and you use these e.g. for sectioning commands as described above.</p>
<p>The <b>pud</b> manual page gives an overview of PUD.</p>
