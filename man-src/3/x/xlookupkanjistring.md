---
title: "XLookupKanjiString(3)"
name: "xlookupkanjistring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xlookupkanjistring/"
description: "jrKanjiString — Kana-to-Kanji Conversion for ordinary keyboard input"
---

<p>UILib_intro – User interface library intro</p> <h2>DESCRIPTION</h2>
<p>User interface libraries are responding to one-chracter or one-key input, return various kinds of information. They include the unfixed character string, fixed character string, marked segment position, status display character string, and candidate list character string.</p>
<p>The application program displays the data according to the returned information. It can also control mode transition by triggering through something other than key pressing (for example, selection through the mouse).</p>
<p>The user interface library provides <i>jrKanjiString</i> and <i>jrKanjiControl</i> for the input through the TTY. It also provides <i>XLookupKanjiString</i> and <i>XKanjiControl</i> for the input through the X window.</p>
<p>Use of the user interface library requires the following:</p>
<dl> 
<dt>-</dt> 
<dd>Through the TTY:</dd>
</dl> <dl> 
<dt>Function</dt> 
<dd>jrKanjiString, jrKanjiControl</dd> 
<dt>Header file</dt> 
<dd>canna/jrkanji.h</dd> 
<dt>Library</dt> 
<dd>libcanna.a, libcanna.so</dd>
</dl> <dl> 
<dt>-</dt> 
<dd>Through the X window:</dd>
</dl> <dl> 
<dt>Function</dt> 
<dd>XLookupKanjiString, XKanjiControl</dd> 
<dt>Header file</dt> 
<dd>canna/kanji.h</dd> 
<dt>Library</dt> 
<dd>libXn.a, libXn.so, libcanna.a, libcanna.so</dd>
</dl> <h2>Outline</h2>
<dl> 
<dt>jrKanjiString</dt> 
<dd>Converts ordinary keyboard input (input through the TTY, input with X) into Kanji strings.</dd> 
<dt>jrKanjiControl</dt> 
<dd>Executes the control with jrKanjiString according to the specified parameters.</dd> 
<dt>XLookupKanjiString</dt> 
<dd>Converts the keyboard input (key event) into Kanji strings in the X window system.</dd> 
<dt>XKanjiControl</dt> 
<dd>Executes the control with XLookupKanjiString according to the specified parameters.</dd>
</dl> <h2>NAME</h2>
<p>jrKanjiString — Kana-to-Kanji Conversion for ordinary keyboard input</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/jrkanji.h&gt;
int jrKanjiString(context_id, ch, buffer_return, bytes_buffer, kanji_status_return)
int context_id;
int ch;
char *buffer_return;
int bytes_buffer;
jrKanjiStatus *kanji_status_return;</code></pre><h2>DESCRIPTION</h2>
<p><i>jrKanjiString</i> converts ordinary keyboard input (input through the TTY, input with X) into Kanji strings.</p>
<p><i>jrKanjiString</i> is a convenient routine which returns the character strings to be displayed. To convert the key input represented in ASCII code, into the Japanese characters, <i>jrKanjiString</i> specifies the input key code using <i>ch</i>. Romaji-to-Kana or Kana-to-Kanji Conversion is executed in <i>jrKanjiString</i>.</p>
<p>For a function or cursor key, specify a special code (listed in <b>``FUNCTION KEYS''</b> below) to <i>jrKanjiString</i>. Do not specify the sequence caused by the key.</p>
<p>For the context identifier specified in <i>context_id</i>, the value is not used as it is. Instead, a context that uses the context identifier as the key is created and used. Thus, the application program may specify any value for the context identifier to be specified for <i>jrKanjiString</i>. It is recommended that the input port's file descriptor be specified for this identifier. If 0 is specified for the identifier, the context prepared as the system default will be used by way of exception.</p>
<p>It is recommended that 0 be specified unless particular consideration is given to the context. The intermediate result to be displayed is returned to the application through <i>kanji_status_return</i>.</p>
<p>Responding to the input, it is necessary to display the intermediate result of Romaji-to-Kana or Kana-to-Kanji Conversion. The application must display the intermediate result according to the information returned by <i>kanji_status_return</i>, which is a jrKanjiStatus type structure.</p>
<p>The jrKanjiStatus structure is defined as follows:</p>

<pre>typedef struct {
  unsigned char *echoStr; /* Character string for local echo */
  int           length;   /* Length of the local echo character string */
  int           revPos;   /* Offset to the reverse display field
                             within local echo character string */
  int           revLen;   /* Length of the reverse display within
                             local echo echo character string */
  unsigned long info;     /* Other information */
  unsigned char *mode;    /* Mode information */
  struct {
    unsigned char *line;  /* Candidate list character string */
    int           length; /* Length of candidate list character string */
    int           revPos; /* Offset to the reverse display field
                             within candidate list character string */
    int           revLen; /* Length of reverse display field within
                             candidate list character string */
  } gline;                /* Information about the candidate list*/
} jrKanjiStatus;</pre>

<p>When Kana-to-Kanji conversion is used during Japanese input, information such as the readings to be converted need to be echoed (local echo). <i>jrKanjiString</i> does not perform display such as local echo. Instead, it returns the character strings to be submitted to local echo, to the application by using the jrKanjiStatus structure.</p>
<p>The EUC character strings to be submitted to local echo include characters already converted into Kana from Romaji and conversion candidate characters. Until the conversion is fixed, they are returned by the <i>echoStr</i> member. At this time, the length of local echo character string is returned by the <i>length</i> member. Also, the starting position and length (bytes) of reverse display area are returned by the <i>revPos</i> and <i>revLen</i> member, respectively. The buffer for local echo character strings is reserved automatically by <i>jrKanjiString</i>. It must be used only for reading. No character string must be written into this buffer.</p>
<p>If no character string is to be submitted to local echo, 0 will be returned by the <i>length</i> member.</p>
<p>The contents to be submitted to local echo may be the same as when <i>jrKanjiString</i> was previously called. (This occurs, for example, when a control code is pressed and the key is disabled.) In this case, -1 returns to the <i>length</i> member.</p>
<p>Mode changes and existence of information about the candidate list are passed by the <i>info</i> member. If <i>info</i> member's KanjiModeInfo bit is on, the character string indicating the new mode will return to <i>mode</i>. If the <i>info</i> member's KanjiGLineInfo bit is on, the <i>gline</i> structure has contained information such as the candidate list.</p>
<p>The character string for candidate list display returns to the <i>gline</i> structure's line member. The length, reverse dispaly starting position, and reverse display duration of the candidate list character string return to the <i>gline</i> structure's <i>line</i>, <i>revPos</i>, and <i>revLen</i>, respectively.</p>
<p>If there is an EUC character string fixed during conversion, it will be stored into buffer <i>buffer_return</i>. In this case, the length (bytes) of this character string will return. If there is no fixed character string, the return value will be 0. Using <i>bytes_buffer</i>, specify the size of the buffer that is to contain the fixed character string (<i>buffer_return</i>). If the fixed character string is longer than <i>bytes_buffer</i>, only the <i>bytes_buffer</i> substring is stored into <i>buffer_return</i>. In this case, the value specified in <i>bytes_buffer</i> will be the return value of <i>jrKanjiString</i>.</p> <h2>FUNCTION KEYS</h2>
<p>For any function key that issue an Escape sequence, specify one of the following codes as <i>ch</i> instead of the Escape sequence:</p>
<dl> 
<dt>Logical name</dt> 
<dd>Code</dd> 
<dt>Nfer</dt> 
<dd>CANNA_KEY_Nfer</dd> 
<dt>Xfer</dt> 
<dd>CANNA_KEY_Xfer</dd> 
<dt>Up</dt> 
<dd>CANNA_KEY_Up</dd> 
<dt>Left</dt> 
<dd>CANNA_KEY_Left</dd> 
<dt>Right</dt> 
<dd>CANNA_KEY_Right</dd> 
<dt>Down</dt> 
<dd>CANNA_KEY_Down</dd> 
<dt>Insert</dt> 
<dd>CANNA_KEY_Insert</dd> 
<dt>Rollup</dt> 
<dd>CANNA_KEY_Rollup</dd> 
<dt>Rolldown</dt> 
<dd>CANNA_KEY_Rolldown</dd> 
<dt>Home</dt> 
<dd>CANNA_KEY_Home</dd> 
<dt>Help</dt> 
<dd>CANNA_KEY_Help</dd> 
<dt>S-Nfer</dt> 
<dd>CANNA_KEY_Shift_Nfer</dd> 
<dt>S-Xfer</dt> 
<dd>CANNA_KEY_Shift_Xfer</dd> 
<dt>S-Up</dt> 
<dd>CANNA_KEY_Shift_Up</dd> 
<dt>S-Left</dt> 
<dd>CANNA_KEY_Shift_Left</dd> 
<dt>S-Right</dt> 
<dd>CANNA_KEY_Shift_Right</dd> 
<dt>S-Down</dt> 
<dd>CANNA_KEY_Shift_Down</dd> 
<dt>C-Nfer</dt> 
<dd>CANNA_KEY_Control_Nfer</dd> 
<dt>C-Xfer</dt> 
<dd>CANNA_KEY_Control_Xfer</dd> 
<dt>C-Up</dt> 
<dd>CANNA_KEY_Control_Up</dd> 
<dt>C-Left</dt> 
<dd>CANNA_KEY_Control_Left</dd> 
<dt>C-Right</dt> 
<dd>CANNA_KEY_Control_Right</dd> 
<dt>C-Down</dt> 
<dd>CANNA_KEY_Control_Down</dd> 
<dt>F1</dt> 
<dd>CANNA_KEY_F1</dd> 
<dt>PF1</dt> 
<dd>CANNA_KEY_PF1</dd>
</dl> <h2>SEE ALSO</h2>
<p>jrKanjiControl(3)</p> <h2>RETURN VALUE</h2>
<p>If an error occurs during input processing, -1 will return as the return value of this function. In this case, the error message will be stored in external variable (char*)jrKanjiError.</p>
<p>If a call to this function causes a character string to be fixed, the length (bytes) of this character string will return. Otherwise, 0 will return.</p> <h2>NAME</h2>
<p>jrKanjiControl — Control the jrKanjiControl modes and processes</p> <h2>SYNOPSIS</h2>
<pre><b>#include &lt;canna/jrkanji.h&gt;</b>
<b>int jrKanjiControl(<i>context_id, request, arg</i>)</b>
<b>int <i>context_id</i>;</b>
<b>int <i>request</i>;</b>
<b>char <i>*arg</i>;</b></pre> <h2>DESCRIPTION</h2>
<p><i>jrKanjiControl</i> executes process request for conversion context <i>context_id</i>. Some processes are accompanied by the argument, specified in <i>arg</i>.</p>
<p><i>jrKanjiControl</i> controls the following 13 functions:</p>
<dl> 
<dt><i>request</i> name</dt> 
<dd>Function</dd> 
<dt>KC_INITIALIZE</dt> 
<dd>Initializes Kana-to-Kanji conversion.</dd> 
<dt>KC_CHANGEMODE</dt> 
<dd>Changes the input mode.</dd> 
<dt>KC_SETWIDTH</dt> 
<dd>Specifies the width used to display the candidate</dd> 
<dt>KC_FINALIZE</dt> 
<dd>Finalizes (terminates) Kana-to-Kanji conversion processing.</dd> 
<dt>KC_SETUNDEFKEYFUNCTION</dt> 
<dd>Sets a function for an undefined key.</dd> 
<dt>KC_SETMODEINFOSTYLE</dt> 
<dd>Specifies whether mode information is represented in numeric form.</dd> 
<dt>KC_KAKUTEI</dt> 
<dd>Fixes the currently entered character string.</dd> 
<dt>KC_KILL</dt> 
<dd>Deletes the currently entered character string.</dd> 
<dt>KC_QUERYMODE</dt> 
<dd>Queries about the current mode.</dd> 
<dt>KC_SETSERVERNAME</dt> 
<dd>Specifies the server to be connected.</dd> 
<dt>KC_SETINITFILENAME</dt> 
<dd>Specifies the customize file.</dd> 
<dt>KC_CLOSEUICONTEXT</dt> 
<dd>Closes the context.</dd> 
<dt>KC_QUERYMAXMODESTR</dt> 
<dd>Obtains the maximum length of mode display character string.</dd>
</dl>
<p>Basically, <i>jrKanjiControl</i> is enabled only for something specified in the context. This rule does not apply to the initialize and terminate processes.</p>
<p>The unfixed character string condition may change, or details of the mode may vary, depending on the <i>jrKanjiControl</i> operation. If this may occur, pass the pointer to a structure that can contain the varied information in the <i>arg</i> field. This structure is defined as follows:</p>

<pre>typedef struct {
  int      val;          /* The length of the character string in the
                            buffer returns. */
  unsigned char *buffer; /* Specifies the buffer used to store the
                            fixed character string. */
  int      bytes_buffer; /* Specifies the size of the above buffer. */
  jrKanjiStatus *ks;     /* Pointer to the structure that contains
                            information about the unfixed character string. */
} jrKanjiStatusWithValue;
</pre>

<p>The <i>jrKanjiControl</i> functions can be executed in the following ways:</p>
<dl> 
<dt>(1)</dt> 
<dd>KC_INITIALIZE — Initializes Kana-to-Kanji conversion.</dd>
</dl> <p>KC_INITIALIZE initializes Kana-to-Kanji conversion by specifying KC_INITIALIZE in the <i>request</i> field. Specify one of the following in arg: (1) the pointer to the char ** type variable used to store the warning message and (2) NULL.</p>
<p>The initialize process is basically executed automatically when <i>jrKanjiString</i>(3) is first called. This is skipped by using <i>jrKanjiControl</i> for initialization.</p>
<p>For example, when control about Kana-to-Kanji conversion is executed using <i>jrKanjiControl</i> before use of <i>jrKanjiString</i>(3), Kana-to-Kanji conversion must be initialized.</p>
<p>When the process terminates normally, 0 returns as the <i>jrKanjiControl</i> return value. When it terminates abnormally, -1 returns.</p>
<p>When KC_INITIALIZE is executed, a warning, rather than an error, may occur. When it occurs, the pointer to the warning character string array is stored in and returns to the variable specified in <i>arg</i>. If no warning occurs, NULL is stored and returns.</p>
<p>(Example)</p>
<pre>  int res; /* Prepare for error return */
  char **warning;
  .....
  res = jrKanjiControl(0, KC_INITIALIZE, &amp;warning);
  if (warning) {
    char **p;
    for (p = warning ; *p ; p++) {
      fprintf(stderr, &quot;%s0, *p);
    }
  }
</pre>

<p>In the library, malloc is done for the warning message returning to the third argument. This message is freed when KC_INITIALIZE or KC_FINALIZE is executed next. The application programmer must not free it. The maximum number of warning messages is restricted to 64 now. The subsequent ones are discarded.</p>
<p>The following warnings may be included in a message:</p>
<dl> 
<dt>-</dt> 
<dd>All customize files including those of the system are unavailable.</dd> 
<dt>-</dt> 
<dd>The customize file contains a syntax error.</dd> 
<dt>-</dt> 
<dd>The Romaji-to-Kana conversion dictionary is unavailable.</dd> 
<dt>-</dt> 
<dd>The Kana-to-Kanji conversion dictionary is unavailable.</dd> 
<dt>-</dt> 
<dd>Connection to the Kana-to-Kanji conversion server is disabled.</dd>
</dl>
<p>If NULL is specified as the third argument, any warning message will be discarded.</p> <dl> 
<dt>(2)</dt> 
<dd>KC_CHANGEMODE — Changes the input mode.</dd>
</dl> <p>KC_CHANGEMODE changes the input mode from the application. Specify KC_CHANGEMODE in the <i>request</i> field. Specify the jrKanjiStatusWithValue structure in <i>arg</i>.</p>
<p>The Japanese mode is changed by specifying the mode number with the <i>val</i> member of jrKanjiStatusWithValue structure. The mode number is indicated by the following macros:</p>
<dl> 
<dt>Macro number</dt> 
<dd>Mode</dd> 
<dt>CANNA_MODE_AlphaMode</dt> 
<dd>Alphabet mode</dd> 
<dt>CANNA_MODE_HenkanMode</dt> 
<dd>Conversion input mode</dd> 
<dt>CANNA_MODE_KigoMode</dt> 
<dd>Symbol input mode</dd> 
<dt>CANNA_MODE_ZenHiraKakuteiMode</dt> 
<dd>Full-wide Hiragana fixed input mode</dd> 
<dt>CANNA_MODE_ZenKataKakuteiMode</dt> 
<dd>Full-wide Katakana fixed mode</dd> 
<dt>CANNA_MODE_HanKataKakuteiMode</dt> 
<dd>Half-wide Katakana fixed input mode</dd> 
<dt>CANNA_MODE_ZenAlphaKakuteiMode</dt> 
<dd>Full-wide alphabet fixed input mode</dd> 
<dt>CANNA_MODE_HanAlphaKakuteiMode</dt> 
<dd>Half-wide alphabet fixed input mode</dd> 
<dt>CANNA_MODE_HexMode</dt> 
<dd>Hexadecimal code input mode</dd> 
<dt>CANNA_MODE_BushuMode</dt> 
<dd>Bushu input mode</dd> 
<dt>CANNA_MODE_TorokuMode</dt> 
<dd>Word register mode</dd>
</dl>
<p>This function causes much dispaly (mode name etc.) to vary in response to a mode change. The display change is returned by the jrKanjiStatusWithValue structure specified as <i>arg</i>.</p>
<p>(Example)</p>
<pre>  jrKanjiStatus ks;
  jrKanjiStatusWithValue ksv;
  unsigned char buf[SOMESIZE];
  .....
  ksv.ks = &amp;ks;
  ksv.buffer = buf;
  ksv.bytes_buffer = SOMESIZE;
  ksv.val = CANNA_MODE_HexMode;
  jrKanjiControl(context, KC_CHANGEMODE, &amp;ksv);
  len = ksv.val;
  .....
/* Information about the unfixed or fixed character string is returned
   by ksv. */</pre>
 <dl> 
<dt>(3)</dt> 
<dd>KC_SETWIDTH — Specifies the width used to display the candidate list.</dd>
</dl> <p>KC_SETWIDTH specifies the number of columns of the area on which the candidate list is to be displayed. The width of one column equals that of an alphabetical or half-wide Katakana character. Each full-wide Kanji character occupies two columns. Using KC_SETWIDTH, specify the width of candidate list display area to be specified in the <i>request</i> field. At this time, specify the number of columns in <i>arg</i>.</p>
<p>(Example)</p>
<pre>  jrKanjiControl(0, KC_SETWIDTH, (char *)60);</pre>
 <dl> 
<dt>(4)</dt> 
<dd>KC_FINALIZE — Finalizes (terminates) processing of Kana-to-Kanji conversion</dd>
</dl> <p>KC_FINALIZE specifies that Kana-to-Kanji conversion also finalizes (terminates) at the end of the program and in other cases. <br/> Be sure to execute this process when terminating Kana-to-Kanji conversion processing. All contents learned up to now are registered in the file. Specify KC_FINALIZE in the <i>request</i> field.</p>
<p>When the process terminates normally, 0 returns. When it terminates abnormally, -1 returns.</p>
<p>When KC_FINALIZE is executed, a warning, rather than an error, may occur. When it occurs, the pointer to the warning character string array is stored in and returns to the variable specified in <i>arg</i>. If no warning occurs, NULL is stored and returns.</p>
<p>(Example)</p>
<p><br/> int res; /* Prepare for error return */
<br/> char **warning;
<br/> .....
<br/> res = jrKanjiControl(0, KC_FINALIZE, &amp;warning);
<br/> if (warning) {
<br/> char **p;</p><p> <br/> for (p = warning ; *p ; p++) { <br/> fprintf(stderr, &quot;%s0, *p); <br/> } <br/> }</p>

<p>In the library, malloc is done for the warning message returning to the third argument. This message is freed when KC_INITIALIZE or KC_FINALIZE is executed next. The application programmer must not free it.</p>
<p>The maximum number of warning messages is restricted to 64 now. The subsequent ones are discarded.</p>
<p>The following warning may be included in a message:</p>
<dl> 
<dt>-</dt> 
<dd>The dictionary cannot be unmounted.</dd>
</dl>
<p>If NULL is specified as the third argument, any warning message will be discarded.</p> <dl> 
<dt>(5)</dt> 
<dd>KC_SETUNDEFKEYFUNCTION — Sets a function for an undefined key.</dd>
</dl> <p>For example, if you press CTRL-t during input of a reading, it is regarded as undefined key input. The following processes are executed, responding to undefined key input:</p>
<dl> 
<dt>Macro name</dt> 
<dd>Process</dd> 
<dt>kc_normal</dt> 
<dd>Beep</dd> 
<dt>kc_through</dt> 
<dd>Passes the input to the application</dd> 
<dt>kc_kakutei</dt> 
<dd>Fixes the input and passes it to the application program.</dd> 
<dt>kc_kill</dt> 
<dd>Deletes the input and passes it to the application program.</dd>
</dl>
<p>If kc_normal is specified, the function set in external variable jrBeepFunc is called automatically by the library when an undefined key is input. If the value is not set in jrBeepFunc, nothing occurs when ``jrBeepFunc == NULL'' appears.</p>
<p>(Example)</p>
<pre>  extern (*jrBeepFunc)(), beep();
  jrBeepFunc = beep;
  jrKanjiControl(0, KC_SETUNDEFKEYFUNCTION, kc_normal);</pre>
 <dl> 
<dt>(6)</dt> 
<dd>KC_SETMODEINFOSTYLE — Specifies mode information representation.</dd>
</dl> <p>You may want to display mode information with data such as the bit map, rather than character strings. In this case, return of numeric data as mode information helps you execute the process. Specify KC_SETMODEINFOSTYLE in <i>jrKanjiControl</i>, and pass 1 to <i>arg</i>. After this, one character representing the mode code (numeric) plus ´@' (0x40) returns to the jrKanjiStatus structure's <i>mode</i> member. To convert the value into the mode code, subtract '@' (0x40) from the returned character string. For the mode codes, see the mode change description of Item (2) KC_CHANGEMODE.</p> <dl> 
<dt>(7)</dt> 
<dd>KC_KAKUTEI, (8) KC_KILL — Kill the currently input character string.</dd>
</dl> <p>You may want to relinquish the currently entered character string for some reason. There are two relinquishing methods. One is to relinquish the character string after including the currently entered character string as a fixed one. The other is to discard the character string completely then relinquish it. For the first method, specify KC_KAKUTEI in <i>jrKanjiControl</i>. For the second method, specify KC_KILL.</p>
<p>Each of the above influences the display. The jrKanjiStatusWithValue must thus be specified as the third argument.</p>
<p>(Example)</p>
<pre>  jrKanjiStatusWithValue ksv;
  jrKanjiStatus ks;
  unsigned char buf[SOMESIZE];
  .....
  ksv.ks = &amp;ks;
  ksv.buffer = buf;
  ksv.bytes_buffer = SOMESIZE;
  jrKanjiControl(context, KC_KAKUTEI, &amp;ksv);
  len = ksv.val;
  .....
</pre>
 <dl> 
<dt>(9)</dt> 
<dd>KC_QUERYMODE — Inquiry about the mode</dd>
</dl> <p>To inquire about the current mode, specify KC_QUERYMODE in <i>jrKanjiControl</i>.</p>
<p>Specify the pointer to the character array in which the mode character string is to be stored. The mode character string is a character string ending with a null character. To return a numeric here, specify KC_SETMODEINFOSTYLE in <i>jrKanjiControl</i> to change the mode character string style.</p>
<p>(Example)</p>
<pre>  char currentMode[MAXMODELEN];
  .....
  jrKanjiControl(0, KC_QUERYMODE, currentMode);
  .....
</pre>
 <dl> 
<dt>(10)</dt> 
<dd>KC_SETSERVERNAME Specifies the server to be connected.</dd>
</dl> <p>KC_SETSERVERNAME enables you to switch the Kana-to-Kanji conversion server without terminating the application program. To set the server to connect as the Kana-to-Kanji conversion server, specify KC_SETSERVERNAME in <i>jrKanjiControl</i>. In the third argument, specify the name of the server to be connected.</p> <dl> 
<dt>(11)</dt> 
<dd>KC_SETINITFILENAME — Specifies the customize file.</dd>
</dl> <p>KC_SETINITFILENAM enables the application program to change the customize file. To change the customize file, specify KC_SETINITFILENAME as the second argument and the file name character string as the third argument. This process must be executed before KC_INTIALIZE.</p>
<p>(Example)</p>
<pre>  char *inifile = &quot;app-own.canna&quot;
  .....
  jrKanjiControl(0, KC_SETINITFILENAME, initfile);
  .....
</pre>
 <dl> 
<dt>(12)</dt> 
<dd>KC_CLOSEUICONTEXT Closes the context.</dd>
</dl> <p>Any integer may be assigned as the context ID that represents the conversion context. A context ID that has never been used can be assigned to <i>jrKanjiString</i> or <i>jrKanjiControl</i>. In this case, initialization for this context is executed to reserve the required memory.</p>
<p>If an input port used up to now is not used, you may want to free the memory reserved for the context ID assigned to this port. To do so, call <i>jrKanjiControl</i> by specifying KC_CLOSEUICONTEXT as the second argument.</p>
<p>Because this process causes a display change, specify jrKanjiStatusWithValue as the third structure.</p>
<p>(Example)</p>
<pre>  jrKanjiStatusWithValue ksv;
  jrKanjiStatus ks;
  unsigned char buf[SOMESIZE];
  .....
  ksv.ks = &amp;ks;
  ksv.buffer = buf;
  ksv.bytes_buffer = SOMESIZE;
  jrKanjiControl(0, KC_CLOSEUICONTEXT, &amp;ksv);
  .....
</pre>
 <dl> 
<dt>(13)</dt> 
<dd>KC_QUERYMAXMODESTR — Obtains the maximum length of mode display character string.</dd>
</dl> <p>The mode display character string can be customized using the initialize file. It is necessary to examine the size of the display area (in the customized resulting mode display character string) that is to be reserved. Specify KC_QUERYMAXMODESTR as the second argument, then call <i>jrKanjiControl</i>. As a result, the number of columns necessary for the mode display character string is returned. The number of columns is represented, defining that the width of one half-wide alphanumeric character is 1.</p>
<p>The third argument is unused; dummy value 0 is assigned to it.</p>
<p>(Example)</p>
<pre>  int max_mode_columns;
  .....
  max_mode_columns = jrKanjiControl(0, KC_QUERYMAXMODESTR, 0);
  .....</pre>
 <h2>NAME</h2>
<p>XLookupKanjiString — Converts the keyboard input into Kanji</p> <h2>SYNOPSIS</h2>
<pre><b>#include &lt;X11/Xlib.h&gt;</b>
<b>#include &lt;X11/kanji.h&gt;</b></pre>
<pre><b>int</b>
<b>XLookupKanjiString(</b><i>event_struct, buffer_return, bytes_buffer,</i><b></b>
<b>                   </b><i>keysym_return, status_return, kanji_status_return</i><b>)</b>
<b>        XKeyEvent </b><i>*event_struct</i><b>;</b>
<b>        char </b><i>*buffer_return</i><b>;</b>
<b>        int </b><i>bytes_buffer</i><b>;</b>
<b>        KeySym </b><i>*keysym_return</i><b>;</b>
<b>        XComposeStatus </b><i>*status_return</i><b>;</b>
<b>        XKanjiStatus </b><i>*kanji_status_return</i><b>;</b></pre> <h2>ARGUMENTS</h2> <dl> 
<dt><i>event_struct</i></dt> 
<dd>Specifies the key event.</dd> 
<dt><i>buffer_return</i></dt> 
<dd>Returns the resulting Kanji string.</dd> 
<dt><i>bytes_buffer</i></dt> 
<dd>Specifies the buffer length.</dd> 
<dt><i>keysym_return</i></dt> 
<dd>Returns the key symbol. NULL may be specified</dd> 
<dt><i>status_return</i></dt> 
<dd>Specifies the pointer to the XCompose structure.</dd> 
<dt><i>kanji_status_return</i></dt> 
<dd>Returns the Kana-to-Kanji conversion status.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XLookupKanjiString</i> is a convenient routine that associates a key event with a Japanese character string. It uses the modifier key bit to processes such as shift, lock, and control.</p>
<p><i>XLookupKanjiString</i> enables eight- and 16-bit Japanese characters to be processed.</p>
<p><i>XLookupKanjiString</i> processes alphabetical characters in the same way as XLookupString.</p>
<p>For Japanese character processing, Romaji-to-Kana conversion and Kana-to-Kanji conversion are done in this function. The XKanjiStatus, defined below, is used during Japanese data input:</p>

<pre>	typedef struct _XKanjiStatus {
	    unsigned char *echoStr;     /* local echo string */
	    int length;		        /* length of echo string */
	    int revPos;                 /* reverse position  */
	    int revLen;                 /* reverse length    */
	    unsigned long info;		/* other information */
	    unsigned char *mode;	/* mode information */
	    struct {
		unsigned char *line;	/* a grance of Kanji characters */
		int length;		/* length of it */
		int revPos;		/* reverse position of it */
		int revLen;		/* reverse length of it */
	    } gline;			/* a grancing line information */
	} XKanjiStatus;
	#define KanjiModeInfo	01
	#define KanjiGLineInfo	02</pre>
<p>When Kana-to-Kanji conversion is used during Japanese input, information such as the readings to be converted need to be echoed (local echo). <i>XLookupKanjiString</i> does not perform display such as local echo. Instead, it returns the character strings to be submitted to local echo, to the application by using the <i>XKanjiStatus</i> structure.</p>
<p>The EUC character strings to be submitted to local echo include characters already converted into Kana from Romaji and conversion candidate characters. Until the conversion is fixed, they are returned by the <i>echoStr</i> member. At this time, the length of local echo character string is returned by the <i>length</i> member. Also, the starting position and length (bytes) of reverse display are returned by the <i>revPos</i> and <i>revLen</i> member, respectively. The buffer for local echo character strings is reserved automatically by <i>XLookupKanjiString</i>. It should be used only for reading. No character string must be written into this buffer.</p>
<p>If no character string is to be submitted to local echo, 0 will return to the length member.</p>
<p>The contents to be submitted to local echo may be the same as when <i>XLookupKanjiString</i> was previously called. (This occurs, for example, when the Shift key is pressed.) In this case, -1 returns to the length member.</p>
<p>Mode changes and existence of information about the candidate list are passed by the <i>info</i> member. If <i>info</i> member's KanjiModeInfo bit is on, the character string indicating the new mode will return to <i>mode</i>. If the info member's KanjiGLineInfo bit is on, the <i>gline</i> structure has contained information such as the candidate list.</p>
<p>The character string for candidate list display returns to the <i>gline</i> structure's line member. The length, reverse dispaly starting position, and reverse display duration of the candidate list character string return to the <i>gline</i> structure's <i>line</i>, <i>revPos</i>, and <i>revLen</i>, respectively.</p>
<p>If there is an EUC character string fixed during conversion, it will be stored in <i>buffer_return</i>. In this case, the length (bytes) of this character string will return as the return value of this function. If there is no fixed character string, the return value will be 0.</p> <h2>NAME</h2>
<p>XKanjiControl — Control the XLookupKanjiString mode and process.</p> <h2>SYNOPSIS</h2>
<pre><b>#include &lt;X11/kanji.h&gt;</b>
<b>int XKanjiControl(<i>dpy, win, request, arg</i>)</b>
<b>Display <i>dpy</i>;</b>
<b>Window <i>win</i>;</b>
<b>int <i>request</i>;</b>
<b>char <i>*arg</i>;</b></pre> <h2>DESCRIPTION</h2>
<p><i>XKanjiControl</i> executes a process that relates to Japanese input within the window defined by <i>dpy</i> and <i>win</i>. The process is specified in <i>request</i>. Some processes are accompanied by the argument, specified in <i>arg</i>.</p>
<p><i>XKanjiControl</i> controls the following functions:</p>
<dl> 
<dt><i>request</i> name</dt> 
<dd>Function</dd> 
<dt>KC_INITIALIZE</dt> 
<dd>Initializes Kana-to-Kanji conversion.</dd> 
<dt>KC_CHANGEMODE</dt> 
<dd>Changes the input mode.</dd> 
<dt>KC_SETWIDTH</dt> 
<dd>Specifies the width used to display the candidate</dd> 
<dt>KC_FINALIZE</dt> 
<dd>Finalizes (terminates) Kana-to-Kanji conversion processing.</dd> 
<dt>KC_SETUNDEFKEYFUNCTION</dt> 
<dd>Sets a function for an undefined key.</dd> 
<dt>KC_SETMODEINFOSTYLE</dt> 
<dd>Specifies whether mode information is represented in numeric form.</dd> 
<dt>KC_KAKUTEI</dt> 
<dd>Fixes the currently entered character string.</dd> 
<dt>KC_KILL</dt> 
<dd>Deletes the currently entered character string.</dd> 
<dt>KC_QUERYMODE</dt> 
<dd>Queries about the current mode.</dd> 
<dt>KC_SETSERVERNAME</dt> 
<dd>Specifies the server to be connected.</dd> 
<dt>KC_SETINITFILENAME</dt> 
<dd>Specifies the customize file.</dd> 
<dt>KC_CLOSEUICONTEXT</dt> 
<dd>Closes the context.</dd> 
<dt>KC_QUERYMAXMODESTR</dt> 
<dd>Obtains the maximum length of mode display character string.</dd>
</dl>
<p>Basically, <i>XKanjiControl</i> is enabled only for the window specified in the <i>dpy</i> and <i>win</i>. This rule does not apply to the initialize and terminate processes.</p>
<p>The unfixed character string condition may change, or details of the mode may vary, depending on the <i>XKanjiControl</i> operation. If this may occur, pass the pointer to a structure that can contain the varied information in the arg field. This structure is defined as follows:</p>

<pre>typedef struct {
  int      val;          /* The length of the character string in the
                            buffer returns. */
  unsigned char *buffer; /* Specifies the buffer used to store the
                            fixed character string. */
  int      bytes_buffer; /* Specifies the size of the above buffer. */
  XKanjiStatus *ks;      /* Pointer to the structure that contains
                            information about the unfixed character string. */
} XKanjiStatusWithValue;
</pre>

<p>The <i>XKanjiControl</i> functions can be executed in the following ways:</p>
<dl> 
<dt>(1)</dt> 
<dd>KC_INITIALIZE — Initializes Kana-to-Kanji conversion.</dd>
</dl> <p>KC_INITIALIZE initializes Kana-to-Kanji conversion by specifying KC_INITIALIZE in the <i>request</i> field. Specify one of the following in arg: (1) the pointer to the char ** type variable used to store the warning message and (2) NULL. The initialize process is basically executed automatically when <i>XLookupKanjiString</i>(3) is first called. This is skipped by using <i>XKanjiControl</i> for initialization.</p>
<p>For example, when control about Kana-to-Kanji conversion is executed using <i>XKanjiControl</i> before use of <i>XLookupKanjiString</i>(3), Kana-to-Kanji conversion must be initialized.</p>
<p>When the process terminates normally, 0 returns as the <i>XKanjiControl</i> return value. When it terminates abnormally, -1 returns.</p>
<p>When KC_INITIALIZE is executed, a warning, rather than an error, may occur. When it occurs, the pointer to the warning character string array is stored in and returns to the variable specified in <i>arg</i>. If no warning occurs, NULL is stored and returns.</p>
<p>(Example)</p>
<pre>  int res; /* Prepare for error return */
  char **warning;
  .....
  res = XKanjiControl(dpy, win, KC_INITIALIZE, &amp;warning);
  if (warning) {
    char **p;
    for (p = warning ; *p ; p++) {
      fprintf(stderr, &quot;%s0, *p);
    }
  }
</pre>

<p>In the library, malloc is done for the warning message returning to the fourth argument. This message is freed when KC_INITIALIZE or KC_FINALIZE is executed next. The application programmer must not free it. The maximum number of warning messages is restricted to 64 now. The subsequent ones are discarded.</p>
<p>The following warnings may be included in a message:</p>
<dl> 
<dt>-</dt> 
<dd>All customize files including those of the system are unavailable.</dd> 
<dt>-</dt> 
<dd>The customize file contains a syntax error.</dd> 
<dt>-</dt> 
<dd>The Romaji-to-Kana conversion dictionary is unavailable.</dd> 
<dt>-</dt> 
<dd>The Kana-to-Kanji conversion dictionary is unavailable.</dd> 
<dt>-</dt> 
<dd>Connection to the Kana-to-Kanji conversion server is disabled.</dd>
</dl>
<p>If NULL is specified as the fourth argument, any warning message will be discarded.</p> <dl> 
<dt>(2)</dt> 
<dd>KC_CHANGEMODE — Changes the input mode.</dd>
</dl> <p>KC_CHANGEMODE changes the input mode from the application. Specify KC_CHANGEMODE in the <i>request</i> field. Specify the XKanjiStatusWithValue structure in <i>arg</i>. The Japanese mode is changed by specifying the <i>mode</i> number with the <i>val</i> member of XKanjiStatusWithValue structure. The mode number is indicated by the following macros:</p>
<dl> 
<dt>Macro number</dt> 
<dd>Mode</dd> 
<dt>CANNA_MODE_AlphaMode</dt> 
<dd>Alphabet mode</dd> 
<dt>CANNA_MODE_HenkanMode</dt> 
<dd>Conversion input mode</dd> 
<dt>CANNA_MODE_KigoMode</dt> 
<dd>Symbol input mode</dd> 
<dt>CANNA_MODE_ZenHiraKakuteiMode</dt> 
<dd>Full-wide Hiragana fixed input mode</dd> 
<dt>CANNA_MODE_ZenKataKakuteiMode</dt> 
<dd>Full-wide Katakana fixed mode</dd> 
<dt>CANNA_MODE_HanKataKakuteiMode</dt> 
<dd>Half-wide Katakana fixed input mode</dd> 
<dt>CANNA_MODE_ZenAlphaKakuteiMode</dt> 
<dd>Full-wide alphabet fixed input mode</dd> 
<dt>CANNA_MODE_HanAlphaKakuteiMode</dt> 
<dd>Half-wide alphabet fixed input mode</dd> 
<dt>CANNA_MODE_HexMode</dt> 
<dd>Hexadecimal code input mode</dd> 
<dt>CANNA_MODE_BushuMode</dt> 
<dd>Bushu input mode</dd> 
<dt>CANNA_MODE_TorokuMode</dt> 
<dd>Word register mode</dd>
</dl>
<p>This function causes much dispaly (mode name etc.) to vary in response to a mode change. The display change is returned by the XKanjiStatusWithValue structure specified as <i>arg</i>.</p>
<p>(Example)</p>
<pre>  XKanjiStatus ks;
  XKanjiStatusWithValue ksv;
  unsigned char buf[SOMESIZE];
  .....
  ksv.ks = &amp;ks;
  ksv.buffer = buf;
  ksv.bytes_buffer = SOMESIZE;
  ksv.val = CANNA_MODE_HexMode;
  XKanjiControl(dpy, win, KC_CHANGEMODE, &amp;ksv);
  len = ksv.val;
  .....
  /* Information about the unfixed or fixed character string is
     returned by ksv. */</pre>
 <dl> 
<dt>(3)</dt> 
<dd>KC_SETWIDTH — Specifies the width used to display the candidate list.</dd>
</dl> <p>KC_SETWIDTH specifies the number of columns of the area on which the candidate list is to be displayed. The width of one column equals that of an alphabetical or half-wide Katakana character. Each full-wide Kanji character occupies two columns. Using KC_SETWIDTH, specify the width of candidate list display area to be specified in the <i>request</i> field. At this time, specify the number of columns in <i>arg</i>.</p>
<p>(Example)</p>
<pre>  XKanjiControl(dpy, win, KC_SETWIDTH, (char *)60);</pre>
 <dl> 
<dt>(4)</dt> 
<dd>KC_FINALIZE — Finalizes (terminates) processing of Kana-to-Kanji conversion</dd>
</dl> <p>KC_FINALIZE specifies that Kana-to-Kanji conversion also finalizes (terminates) at the end of the program and in other cases. Be sure to execute this process when terminating Kana-to-Kanji conversion processing. All contents learned up to now are registered in the file. Specify KC_FINALIZE in the <i>request</i> field.</p>
<p>When the process terminates normally, 0 returns. When it terminates abnormally, -1 returns.</p>
<p>When KC_INITIALIZE is executed, a warning, rather than an error, may occur. When it occurs, the pointer to the warning character string array is stored in and returns to the variable specified in arg. If no warning occurs, NULL is stored and returns.</p>
<p>(Example)</p>
<p><br/> int res; /* Prepare for error return */
<br/> char **warning;
<br/> .....
<br/> res = XKanjiControl(dpy, win, KC_FINALIZE, &amp;warning);
<br/> if (warning) {
<br/> char **p;</p><p> <br/> for (p = warning ; *p ; p++) { <br/> fprintf(stderr, &quot;%s0, *p); <br/> } <br/> }</p>

<p>In the library, malloc is done for the warning message returning to the fourth argument. This message is freed when KC_INITIALIZE or KC_FINALIZE is executed next. The application programmer must not free it.</p>
<p>The maximum number of warning messages is restricted to 64 now. The subsequent ones are discarded.</p>
<p>The following warning may be included in a message:</p>
<dl> 
<dt>-</dt> 
<dd>The dictionary cannot be unmounted.</dd>
</dl>
<p>If NULL is specified as the fourth argument, any warning message will be discarded.</p> <dl> 
<dt>(5)</dt> 
<dd>KC_SETUNDEFKEYFUNCTION — Sets a function for an undefined key.</dd>
</dl> <p>For example, if you press CTRL-t during input of a reading, it is regarded as undefined key input. The following processes are executed, responding to undefined key input:</p>
<dl> 
<dt>Macro name</dt> 
<dd>Process</dd> 
<dt>kc_normal</dt> 
<dd>Beep</dd> 
<dt>kc_through</dt> 
<dd>Passes the input to the application program.</dd> 
<dt>kc_kakutei</dt> 
<dd>Fixes the input and passes it to the application program.</dd> 
<dt>kc_kill</dt> 
<dd>Deletes the input and passes it to the application program.</dd>
</dl>
<p>If kc_normal is specified, the function set in external variable <i>jrBeepFunc</i> is called automatically by the library when an undefined key is input. If the value is not set in jrBeepFunc, nothing occurs when &quot;jrBeepFunc == NULL&quot; appears.</p>
<p>(Example)</p>
<pre>  extern (*jrBeepFunc)(), beep();
  jrBeepFunc = beep;
  XKanjiControl(dpy, win, KC_SETUNDEFKEYFUNCTION, kc_normal);</pre>
 <dl> 
<dt>(6)</dt> 
<dd>KC_SETMODEINFOSTYLE — Specifies mode information representation.</dd>
</dl> <p>You may want to display mode information with data such as the bit map, rather than character strings. In this case, return of numeric data as mode information helps you execute the process. Specify KC_SETMODEINFOSTYLE in <i>XKanjiControl</i>, and pass 1 to <i>arg</i>. After this, one character representing the mode code (numeric) plus ´@' (0x40) returns to the XKanjiStatus structure's <i>mode</i> member. To convert the value into the mode code, subtract '@' (0x40) from the returned character string. For the mode codes, see the mode change description of Item (2) KC_CHANGEMODE.</p> <dl> 
<dt>(7)</dt> 
<dd>KC_KAKUTEI, (8) KC_KILL — Kill the currently input character string.</dd>
</dl> <p>You may want to relinquish the currently entered character string for some reason. There are two relinquishing methods. One is to relinquish the character string after including the currently entered character string as a fixed one. The other is to discard the character string completely then relinquish it. For the first method, specify KC_KAKUTEI in <i>jrKanjiControl</i>. For the second method, specify KC_KILL.</p>
<p>Each of the above influences the display. The XKanjiStatusWithValue must thus be specified as the fourth argument.</p>
<p>(Example)</p>
<pre>  XKanjiStatusWithValue ksv;
  XKanjiStatus ks;
  unsigned char buf[SOMESIZE];
  .....
  ksv.ks = &amp;ks;
  ksv.buffer = buf;
  ksv.bytes_buffer = SOMESIZE;
  XKanjiControl(dpy, win, KC_KAKUTEI, &amp;ksv);
  len = ksv.val;
  .....
</pre>
 <dl> 
<dt>(9)</dt> 
<dd>KC_QUERYMODE — Inquiry about the mode</dd>
</dl> <p>To inquire about the current mode, specify KC_QUERYMODE in <i>XKanjiControl</i>.</p>
<p>Specify the pointer to the character array in which the mode character string is to be stored. The mode character string is a character string ending with a null character. To return a numeric here, specify KC_SETMODEINFOSTYLE in <i>XKanjiControl</i> to change the mode character string style.</p>
<p>(Example)</p>
<pre>  char currentMode[MAXMODELEN];
  .....
  XKanjiControl(dpy, win, KC_QUERYMODE, currentMode);
  .....
</pre>
 <dl> 
<dt>(10)</dt> 
<dd>KC_SETSERVERNAME — Specifies the server to be connected.</dd>
</dl> <p>KC_SETSERVERNAME enables you to switch the Kana-to-Kanji conversion server without terminating the application program. To set the server to connect as the Kana-to-Kanji conversion server, specify KC_SETSERVERNAME in <i>XKanjiControl</i>. In the fourth argument, specify the name of the server to be connected.</p> <dl> 
<dt>(11)</dt> 
<dd>KC_SETINITFILENAME — Specifies the customize file.</dd>
</dl> <p>KC_SETINITFILENAM enables the application program to change the customize file. To change the customize file, specify KC_SETINITFILENAME as the third argument and the file name character string as the fourth argument. This process must be executed before KC_INTIALIZE.</p>
<p>(Example)</p>
<pre>  char *inifile = &quot;app-own.canna&quot;
  .....
  XKanjiControl(dpy, win, KC_SETINITFILENAME, initfile);
  .....
</pre>
 <dl> 
<dt>(12)</dt> 
<dd>KC_CLOSEUICONTEXT Closes the context.</dd>
</dl> <p>When <i>XKanjiControl</i> or <i>XLookupKanjiString</i> is called, one conversion context is assigned to combination of <i>dpy</i> and <i>win</i>. Combination of <i>dpy</i> and <i>win</i> not used yet can be specified for <i>XKanjiControl</i> or <i>XLookupKanjiString</i>. When this is done, a new context is created for the window and the required memory is reserved.</p>
<p>If a window used up to now is not used, you may want to free the context memory that has been assigned to this window. To do so, call <i>XKanjiControl</i> by specifying KC_CLOSEUICONTEXT as the third argument.</p>
<p>Because this process causes a display change, specify XKanjiStatusWithValue as the fourth structure.</p>
<p>(Example)</p>
<pre>  XKanjiStatusWithValue ksv;
  XKanjiStatus ks;
  unsigned char buf[SOMESIZE];
  .....
  ksv.ks = &amp;ks;
  ksv.buffer = buf;
  ksv.bytes_buffer = SOMESIZE;
  XKanjiControl(dpy, win, KC_CLOSEUICONTEXT, &amp;ksv);
  .....
</pre>
 <dl> 
<dt>(13)</dt> 
<dd>KC_QUERYMAXMODESTR — Obtains the maximum length of mode display character string.</dd>
</dl> <p>The mode display character string can be customized using the initialize file. It is necessary to examine the size of the display area (in the customized resulting mode display character string) that is to be reserved. Specify KC_QUERYMAXMODESTR as the third argument, then call <i>XKanjiControl</i>. As a result, the number of columns necessary for the mode display character string is returned. (The number of columns is represented, defining that the width of one half-wide alphanumeric character is 1.</p>
<p>The fourth argument is unused; dummy value 0 is assigned to it.</p>
<p>(Example)</p>
<pre>  int max_mode_columns;
  .....
  max_mode_columns = XKanjiControl(dpy, win, KC_QUERYMAXMODESTR, 0);
  .....</pre>
