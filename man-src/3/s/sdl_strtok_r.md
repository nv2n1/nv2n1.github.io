---
title: "SDL_strtok_r(3)"
name: "sdl_strtok_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strtok_r/"
description: "SDL_strtok_r – This works exactly like strtok_r() but doesn't require access to a C runtime."
---

<p>SDL_strtok_r – This works exactly like strtok_r() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_strtok_r(char *str, const char *delim, char **saveptr);</code></pre><h2>DESCRIPTION</h2>
<p>Break a string up into a series of tokens.</p>
<p>To start tokenizing a new string, <b>str</b> should be the non-NULL address of the string to start tokenizing. Future calls to get the next token from the same string should specify a NULL.</p>
<p>Note that this function will overwrite pieces of <b>str</b> with null chars to split it into tokens. This function cannot be used with const/read-only strings!</p>
<p><b>saveptr</b> just needs to point to a <b>char *</b> that can be overwritten; SDL will use this to save tokenizing state between calls. It is initialized if <b>str</b> is non-NULL, and used to resume tokenizing when <b>str</b> is NULL.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>the string to tokenize, or NULL to continue tokenizing.</dd> 
<dt><i>delim</i></dt> 
<dd>the delimiter string that separates tokens.</dd> 
<dt><i>saveptr</i></dt> 
<dd>pointer to a char *, used for ongoing state.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns A pointer to the next token, or NULL if no tokens remain.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
