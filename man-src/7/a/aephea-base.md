---
title: "aephea-base(7)"
name: "aephea-base"
section: "7"
letter: "a"
url: "/docs/linux/man/7-aephea-base/"
description: "aephea-base – a description of Aephea base definitions"
---

<p>aephea-base – a description of Aephea base definitions</p>
<p>The macros in this package have been ported to both html and troff.</p> <h2>DESCRIPTION</h2><p><i>aephea-base</i> - A description of Aephea base definitions. The macros in this package have been ported to both html and troff. This package is used by the Aephea simpledocument<i> class</i> <i>and by the Portable Unix Documentation (pud) mini-languages for</i> <i>authoring manual pages (</i><b>pud-man</b><i>) and the pud language</i> <i>for faq authoring (</i><b>pud-faq</b><i>).</i></p>
<p>There is a small list of known issues in the <b>ISSUES</b> section, mostly concerning the troff device. These should generally be of no concern at all, but if you run into trouble look there first. A quick glance through the list <i>before</i> you run into trouble may be the wisest thing to do.</p> <h2>INTRODUCTION TO THE ITEMIZE ENVIRONMENT</h2><p>The <i>itemize</i> environemnt is the Aephea workhorse for lists, enumerations, itemizations, and other tailed creatures. A simple and valid use is for example</p>

<pre>  \begin{itemize}
      \item{\bf{foo}}
      \car{
         For I am foo.
         }
      \items{
         {\bf{barra}}
         {\bf{zuttelezut}}
      }
      \car{
         For we are bar and zut.
         }
   \end{itemize}</pre>
<p>This source result in the following output:</p>
<p> <br/> <b>foo</b> <br/> For I am foo. <br/> <br/> <br/> <b>barra</b> <br/> <br/> <br/> <b>zuttelezut</b> <br/> <br/> <br/> For we are bar and zut. <br/>
</p>
<p>This is not impressive at all, but it gives an idea of how itemize works. The following example is a single itemize environment providing a rollercoasterride through most of the features of the itemize environment. As shown below, it is possible to change all the itemize settings and styles at will even within a single itemize instance. Of course this is not useful at all except for demonstrating the <i>itemize</i> capabilities, but it goes to show that the itemize macros are quite robust (by virtue of modularity).</p>
<p><b>NOTE</b> <br/> The entire listing below was put in Aephea's <i>spacing</i> environment, described further below. The environment was used to create extra margins on the two sides. <br/>
</p>
<p> <br/> <br/> 1 Spacing modes <i>compact</i> and <i>cascade</i> are determined by the key <i>flow</i>. The current mode is <i>compact</i>, meaning that the itemize token and the ensuing text are on the same line. Below, compact mode is switched off (approximately) halfway. The <i>interitem</i> key determines the amount skipped between an item description and the next item. <br/>
</p>
<p> <br/> <br/> 2 Several item modes (custom, mark, enumeration). <br/>
</p>
<p> <br/> <br/> 3 Several enumeration modes (roman, arabic, alphabetic). <br/>
</p>
<p> <br/> <br/> iv) The style of a list can be changed while in the middle of it. <br/>
</p>
<p> <br/> <br/> v) Nuther item. <br/>
</p>
<p> <br/> <br/> vi) The list can be 'interupted' and resumed (by means of the \intermezzo#1<i> macro).</i> <br/>
</p>
<p>Perhaps you wonder what good is THAT for, and justly so. The \intermezzo#1<i> macro should only be used inbetween different</i> <i>items, i.e. it should </i><i>not</i><i> split content belonging to a single item.</i> <br/>
</p>
<p> <br/> <br/> [7] Items can be optionally and automatically right and/or left delimited. The current item is delimited with square brackets. <br/>
</p>
<p> <br/> [8] Items can be left or right aligned. <br/>
</p>
<p> <br/> [9] Items can be stacked, which is supported only when <i>flow</i> is set to <i>cascade</i>. <br/>
</p>
<p> <br/> [10] <br/> Beginning with this item, <i>flow</i> is set to <i>cascade</i>. <br/>
</p>
<p> <br/> Implying <br/> <br/> <br/> That <br/> <br/> <br/> Stacking <br/> <br/> <br/> is now possible. <br/>
</p>
<p> <br/> <br/> [12] <br/> (back to right-align) The itemcounter just keeps running by the way. <br/>
</p>
<p> <br/> <br/> [18] (back to compact) But the counter can be manipulated at will. <br/>
</p>
<p> <br/> <br/> • A bullet item. <br/> <br/> <br/> <br/> • Now <i>interitem</i> is set to 0 (affecting the current list), and a new list is started contiguous to the present text (by having its margintop set to 0). <br/> <br/> <br/> a. Hubris <br/> <br/> <br/> <br/> b. Laziness <br/> <br/> <br/> <br/> c. Impatience <br/> Are the three virtues of programming. <br/> <br/> <br/> <br/> • This concludes a listing showing most of the itemize capabilities. <br/> <br/>
</p> <h2>USING THE ITEMIZE ENVIRONMENT</h2><p>You steer the itemize environment by providing it with tag-value pairs like so:</p>

<pre>   \begin{itemize}{
      {flow}{compact}
      {interitem}{1}
      {align}{right}
      {type}{abc}
      {rp}{.}
   }</pre>
<p>This is the list of tags that you may use.</p>
<p> <br/> <i>margintop</i> <br/> Top of table, anomalous unit (ems), default 0. <br/>
</p>
<p> <br/> <i>interitem</i> <br/> Paragraph skip in <i>ems</i> inbetween items, default 0. <br/>
</p>
<p> <br/> <i>flow</i> <br/> Set to compact or cascade <br/>
</p>
<p> <br/> <i>textindent</i> <br/> Width of text indent in ems. <br/>
</p>
<p> <br/> <i>itemmargin</i> <br/> Width of item margin in ems (for right-aligned items). <br/>
</p>
<p> <br/> <i>mark</i> <br/> E.g. \*{itembullet}<i> (if type=mark), affects \item</i>. <br/>
</p>
<p> <br/> <i>align</i> <br/> One of left or right (item alignment), default left. <br/>
</p>
<p> <br/> <i>class_all</i> <br/> class name assigned to all block-level elements <br/>
</p>
<p> <br/> <i>lp</i> <br/> What's printed immediately to the left of an item. <br/>
</p>
<p> <br/> <i>rp</i> <br/> What's printed immediately to the right of an item. <br/>
</p>
<p> <br/> <i>type</i> <br/> One of mark, roman, abc, arabic, affects \item<i>.</i> <br/>
</p>
<p> <br/> <i>itemcount</i> <br/> The count of items seen so far, e.g. 13 right now. <br/>
</p>
<p>You need to know that the itemize environment internally maps these tags to dollar keys simply by prepending a dollar. Thus, if you want to reset one of the values associated with such a tag, you need to do e.g.</p>

<pre>   \set{$align}{right}
   \set{$itemcount}{30}</pre>
<p>A more robust to do this is to ensure that the modified key is retrieved from the right dictionary, i.e. the top-level <i>itemize</i> dictionary, as follows.</p>

<pre>   \set{{dict}{itemize}}{$align}{right}
   \set{{dict}{itemize}}{$itemcount}{30}</pre>
 <h2>THE SPACING ENVIRONMENT</h2><p>Its syntax is identical to that of the <i>itemize</i> environment. It accepts tags <i>left</i>, <i>right</i>, <i>top</i>, and <i>bottom</i>. These should receive numeric values. The associated unit is <i>em</i>.</p>
<p>The troff device does not yet support the <i>top</i> and <i>bottom</i> tags.</p> <h2>MACROS</h2><p> <br/> \<b>enref#2</b> <br/> <br/> <br/> \<b>iref#2</b> <br/> <br/> <br/> \<b>lref#2</b> <br/> <br/> <br/> \<b>aref#2</b> <br/> <br/> <br/> \<b>httpref#1</b> <br/> <br/> <br/> \<b>sibref#1</b> <br/> <br/> <br/> \<b>sibref#2</b> <br/> <br/> <br/> \<b>sibref#3</b> <br/> <br/> <br/> \enref#2<b> </b><i>creates</i><b> a link for which the first argument is the anchor</b> <b>and for which the second argument is the content (which can be left empty).</b> <b>\iref#2</b><i> takes such an anchor as the first argument and it takes content</i> <i>that carries the link as the second argument. \lref#2</i><b> takes a file name</b> <b>(possibly including a relative or absolute path) as the first argument and</b> <b>content as the second argument. \aref#2</b><i> takes a URL (later possibly a</i> <i>URI) as the first argument and content as the second argument. \sibref#2</i><b></b> <b>takes a label as argument which presumably is the name of some application.</b> <b>It may append an extension depending on the current device, and it assumes</b> <b>that label + extension</b><i> is the name of a file in the current directory.</i> <i>The second argument is displayed in the text. For \sibref#1</i><b> the</b> <b>displayed text is the same as the label. For \sibref#3</b><i> the second</i> <i>argument is an additional anchor within the file being linked to, and</i> <i>the third argument is the displayed text.</i> <i>\httpref#1</i><b> simply prints a URL which will be active when html is output.</b> <br/>
</p>
<p> <br/> \<b>par#1</b> <br/> <br/> <br/> \<b>cpar#2</b> <br/> <br/> <br/> \<b>car#1</b> <br/> <br/> <br/> \<b>ccar#2</b> <br/> <br/> <br/> These are all paragraph macros that carry the paragraph content as the last argument. The first argument of \cpar#2<b> and \ccar#2</b> is the caption. These macros will ensure well-formedness for devices that support it, such as html. Use \car#1<b> where you don't need a paragraph skip, but just need to</b> <b>indicate that you are in text mode again. You can simply always use</b> <b>\par#1</b> and never use \car#1<b>. If you care about the details of spacing</b> <b>though, or if you have particular trouble for example in creating an itemize</b> <b>environment where you do not want top and bottom margins, then it could be</b> <b>worthwile to turn to \car#1</b>. Examples for using \car#1<b> are:</b> <br/> <br/> <br/> • After an environment that always carries a bottom margin. <br/> <br/> <br/> <br/> • After an environment that does <i>not</i> carry a bottom margin, and where you specifically want the environment to be contiguous to the enclosing text. The listing you are currently reading is an example of this. <br/> As promised. The \car<i> macro may feel a little unusual. If you don't mind</i> <i>standing the chance of a little spurious vertical white-space just use</i> <i>\par</i> all the time. If you really need it, such as in an 'inline' listing as above, the \car<i> macro is ready to do the job.</i> <br/>
</p>
<p> <br/> \<b>bf#1</b> <br/> <br/> <br/> \<b>it#1</b> <br/> <br/> <br/> \<b>tt#1</b> <br/> <br/> <br/> \<b>v#1</b> <br/> <br/> <br/> \<b>ftinc#2</b> <br/> <br/> <br/> \<b>ftdec#2</b> <br/> <br/> <br/> The first four items set their argument in the <b>font</b> <i>specified</i>. \tt#1<i> and \v#1</i> both denote a typewriter font. <i>These macros should</i> <i>not be nested if troff is to be among the output devices</i>. Support for the last two items is not yet very robust. They temporarily increment respectively decrement the font by the amount of the first argument and apply the resulting setting to the second argument. <br/>
</p>
<p> <br/> \<b>verbatim#1</b> <br/> <br/> <br/> \<b>verbatix#1</b> <br/> <br/> <br/> Make the device output the contents verbatim in a mono-spaced font, obeying spaces and newlines. This does not prohibit expansion of macros, use \protect#1<b> for that. The macro \verbatim#1</b> will create a non-breaking environment. <br/>
</p> <h2>ISSUES</h2><p><b>Nesting</b> <br/> Do not nest \bf#1<b>, \it#1</b>, \tt#1<b>, or \v#1</b> macros if troff is among the output devices. It will yield unexpected results. <br/>
</p>
<p>The rest of this list pertains to the <i>itemize</i> environment. <br/>
</p>
<p> <br/> <b>Margins</b> <br/> Do not use fractional values for textindent<b> and itemmargin</b> in the itemize environment, if troff is among the output devices. The reason is that the Aephea macros use the difference between these two values and pass them on to the output devices. Troff rounds all values it gets and thus the additive relationship between the values may be lost. <br/>
</p>
