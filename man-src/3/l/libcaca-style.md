---
title: "libcaca-style(3)"
name: "libcaca-style"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcaca-style/"
description: "libcaca-style – Libcaca coding style"
---

<p>libcaca-style – Libcaca coding style</p> <h2>General guidelines</h2>
<p>A pretty safe rule of thumb is: look at what has already been done and try to do the same.</p>

<ul> <li>Tabulations should be avoided and replaced with <i>eight</i> spaces.</li> <li>Indentation is generally 4 spaces.</li> <li>Lines should wrap at most at 79 characters.</li> <li>Do not leave whitespace at the end of lines.</li> <li>Do not use multiple spaces for anything else than indentation.</li> <li>Code qui fait des warnings == code de porc == deux baffes dans ta gueule</li>
</ul> <h2>C coding style</h2>
<p>Try to use short names whenever possible (i for indices, w for width, cv for canvas...). Macros are always uppercase, variable and function names are always lowercase. Use the underscore to separate words within names:</p>

<pre>#define BROKEN 0
#define MAX(x, y) ((x &gt; y) ? (x) : (y))
unsigned int x, y, w, h;
char *font_name;
void frobulate_every_three_seconds(void);</pre>
<p>const is a <i>suffix</i>. It's char const *foo, not const char *foo.</p>

<p>Use spaces after commas and between operators. Do not use spaces after an opening parenthesis or before a closing one:</p>

<pre>a += 2;
b = (a * (c + d));
x = min(x1, x2, x3);</pre>
<p>Do not put a space between functions and the corresponding opening parenthesis:</p>

<pre>int function(int);</pre>
<p>A space can be inserted after keywords such as for, while or if, but consistency with the rest of the page is encouraged:</p>

<pre>if(a == b)
    return;
if (p == NULL)</pre>
<p>Do not put parentheses around return values:</p>

<pre>return a + (b &amp; x) + d[10];</pre>
<p>Opening braces should be on a line of their own, aligned with the current block. Braces are optional for one-liners:</p>

<pre>int function(int a)
{
    if(a &amp; 0x84)
        return a;
    if(a &lt; 0)
    {
        return -a;
    }
    else
    {
        a /= 2;
        switch(a)
        {
            case 0:
            case 1:
                return -1;
                break;
            default:
                return a;
        }
    }
}</pre> <h2>C++ coding style</h2>
<p>Nothing here yet.</p>
