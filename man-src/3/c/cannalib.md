---
title: "cannalib(3)"
name: "cannalib"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cannalib/"
description: "CannaLib_intro – Kana-to-Kanji Conversion Library Intro"
---

<p>CannaLib_intro – Kana-to-Kanji Conversion Library Intro</p> <h2>DESCRIPTION</h2>
<p>Canna provides the following three libraries:</p>
<dl> 
<dt>-</dt> 
<dd>High-level libraries</dd>
</dl> <p>From application programs, high-level libraries are available without considering Kana-to-Kanji Conversion. Processes such as selecting candidates (including candidate list display) are executed by the Kana-to-Kanji Conversion system. Only fixed character strings are passed to the application. If the Kana-to-Kanji Conversion front end is being used for TTY input, the read (cooked mode) system call in terminal input is regarded as a high-level library. In this case, scanf, which uses it, is also regarded as a higo-level library. The Japanese version of Athena Widget (Text Wideget) in the X Window System is a more typical library that is regarded as a high-level library.</p> <dl> 
<dt>-</dt> 
<dd>User interface libraries</dd>
</dl> <p>Responding to one-character or one-key input, user interface libraries return various kinds of information. They include the unfixed character string, fixed character string, marked segment position, status dispaly character string, and candidate list character string. The libraries at this level do not provide the detailed functions involving dictionary maintenance or learning control. There is a little remaining room of divising the display fields although rough lines for Japanese input user interface are restricted. It is recommended that application interfaces at this level be used for an application that desires to obtain keys in raw mode in the TTY. Also, it is recommended that they be used for an application that desires to input and display graphics and characters in a single window.</p> <dl> 
<dt>-</dt> 
<dd>Dictionary access libraries</dd>
</dl> <p>Dictionary access libraries are used to control dictionary access or candidate selection directly. Kana-to-Kanji Conversion libraries at this level provide various function interfaces. They include starting the use of Kana-to-Kanji Conversion system, converting the reading into Kanji, changing the splitting of sentence-segment, fetching Next or Previous Candidate, controlling dictionary learning, and maintaining dictionaries. Dictionary access libraries are used to construct a user interface or high-level library. It is recommended that they not be used by ordinary users.</p> <p>Canna provides three header files and three libraries. Their outlines are listed below:</p>
<dl> 
<dt>-</dt> 
<dd>Header files</dd>
</dl> <dl> 
<dt>X11/kanji.h</dt> 
<dd>Used to input or output Japanese data with X.</dd> 
<dt>canna/jrkanji.h</dt> 
<dd>Used to input or output TTY-level Japanese data.</dd> 
<dt>canna/RK.h</dt> 
<dd>Used to use a dictionary access library.</dd>
</dl> <dl> 
<dt>-</dt> 
<dd>Libraries</dd>
</dl> <dl> 
<dt>libXnw</dt> 
<dd>Japanese version of Athena Widget Xaw. The application program does not need to consider Kana-to-Kanji Conversion.</dd> 
<dt>libXn</dt> 
<dd>Used to process Japanese data with X. When using XLookupKanjiString or XDrawKanjiString, you must link this library.</dd> 
<dt>libcanna</dt> 
<dd>Kernel for Japanese data input</dd>
</dl> <p>Library link and header file include must be done as follows, depending on the function you use:</p>
<dl> 
<dt>-</dt> 
<dd>Athena Widget</dd>
</dl> <dl> 
<dt>Header file</dt> 
<dd>canna/kanji.h</dd> 
<dt>Library</dt> 
<dd>libXnw, libXn, libcanna</dd>
</dl> <dl> 
<dt>-</dt> 
<dd>XDrawKanjiString</dd>
</dl> <dl> 
<dt>Header file</dt> 
<dd>canna/kanji.h</dd> 
<dt>Library</dt> 
<dd>libXn</dd>
</dl> <dl> 
<dt>-</dt> 
<dd>XLookupKanjiString, XKanjiControl</dd>
</dl> <dl> 
<dt>Header file</dt> 
<dd>canna/kanji.h</dd> 
<dt>Library</dt> 
<dd>libXn, libcanna</dd>
</dl> <dl> 
<dt>-</dt> 
<dd>jrKanjiString, jrKanjiControl</dd>
</dl> <dl> 
<dt>Header file</dt> 
<dd>canna/jrkanji.h</dd> 
<dt>Library</dt> 
<dd>libcanna</dd>
</dl> <dl> 
<dt>-</dt> 
<dd>Dictionary access library</dd>
</dl> <dl> 
<dt>Header file</dt> 
<dd>canna/RK.h</dd> 
<dt>Library</dt> 
<dd>libcanna</dd>
</dl> <h2>Conversion context</h2>
<p>Canna enables you to perform two or more Kana-to-Kanji Conversion processes simultaneously. Conversion contextsare used to control management of the respective Kana-to-Kanji Conversion processes. The internal data needed for Kana-to-Kanji Conversion is secured in each context.</p>
<p>The application identifies each conversion context by the context number. It is an integer equal to or larger than 0, and used as the first parameter of any Kana-to-Kanji Conversion function.</p>
<p>Immediately after dictionary access library RkInitialize(3) initializes Kana-to-Kanji Conversion, there is only the standard context, which has the context number 0. It can be used by any application that uses only one context.</p> <h2>Outline of Successive Segment Conversion:</h2>
<p>Successive Segment Conversion analyzes the specified Hiragana string, and splits it into a few elements called sentence segments, or Bunsetsu. An example of analysis is shown below:</p>

<pre>  ``KANAWOKANJINIHENKANSURU''
  KANAWO        KANAWO(1)     KANAWO(2)
  KANJINI       KANJINI(1)    KANJINI(2)    KANJINI(3)    KANJINI(4)
  HENKANSURU    HENKANSURU(1) HENKANSURU(2) HENKANSURU(3)</pre>

<p>Each function provided by the dictionary access library's Successive Segment Conversion may either modify the result of this analysis or obtain the analysis information. It assumes a two-dimensional candidate address.</p>
<p>Segment numbers 0, 1, ..., N-1 are assigned leftward to the N segments that have been analyzed. The currently marked candidate is called the current candidate.</p>
<p>For example, ``KANAWO'' may be specified as a candidate having Segment Number 0 and Candidate Number 0. The library instead assumes current segment and candidate in the context to simplify the parameters.</p> <h2>SEE ALSO</h2>
<p>uilib(3) - User Interface Library</p>
<p>diclib(3) - Dictionary Access Library</p>
