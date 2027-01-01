---
title: "CamlinternalMenhirLib.LexerUtil(3)"
name: "camlinternalmenhirlib-lexerutil"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-lexerutil/"
description: "CamlinternalMenhirLib.LexerUtil – no description"
---

<p>CamlinternalMenhirLib.LexerUtil – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.LexerUtil</p> <h2>Documentation</h2>
<p>Module <b>LexerUtil</b> <br/> : <b>sig end</b></p>

<p><i>val init</i> : <b>string -&gt; Lexing.lexbuf -&gt; Lexing.lexbuf</b></p>

<p><b>init filename lexbuf</b> initializes the lexing buffer <b>lexbuf</b> so that the positions that are subsequently read from it refer to the file <b>filename</b> . It returns <b>lexbuf</b> .</p>

<p><i>val read</i> : <b>string -&gt; string * Lexing.lexbuf</b></p>

<p><b>read filename</b> reads the entire contents of the file <b>filename</b> and returns a pair of this content (a string) and a lexing buffer that has been initialized, based on this string.</p>

<p><i>val newline</i> : <b>Lexing.lexbuf -&gt; unit</b></p>

<p><b>newline lexbuf</b> increments the line counter stored within <b>lexbuf</b> . It should be invoked by the lexer itself every time a newline character is consumed. This allows maintaining a current the line number in <b>lexbuf</b> .</p>

<p><i>val range</i> : <b>Lexing.position * Lexing.position -&gt; string</b></p>

<p><b>range (startpos, endpos)</b> prints a textual description of the range delimited by the start and end positions <b>startpos</b> and <b>endpos</b> . This description is one line long and ends in a newline character. This description mentions the file name, the line number, and a range of characters on this line. The line number is correct only if <b>newline</b> has been correctly used, as described dabove.</p>

<p><i>val tabulate</i> : <b>('a -&gt; bool) -&gt; (unit -&gt; 'a) -&gt; unit -&gt; 'a</b></p>

<p><b>tabulate is_eof lexer</b> tabulates the lexer <b>lexer</b> : that is, it immediately runs this lexer all the way until an EOF token is found, stores the tokens in an array in memory, and returns a new lexer which (when invoked) reads tokens from this array. The function <b>lexer</b> is not allowed to raise an exception, and must produce a finite stream of tokens: that is, after a finite number of invocations, it must return a token that is identified by the function <b>is_eof</b> as an EOF token.</p>
<p>Both the existing lexer <b>lexer</b> and the new lexer returned by <b>tabulate</b> <br/> is_eof lexer are functions of type <b>unit -&gt; 'a</b> , where the type <b>'a</b> is likely to be instantiated with a triple of a token and two positions, as per the revised lexer API described in the module <b>CamlinternalMenhirLib.Convert</b> .</p>
