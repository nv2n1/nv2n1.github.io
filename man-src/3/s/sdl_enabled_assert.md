---
title: "SDL_enabled_assert(3)"
name: "sdl_enabled_assert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_enabled_assert/"
description: "SDL_enabled_assert – The macro used when an assertion is enabled."
---

<p>SDL_enabled_assert – The macro used when an assertion is enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_enabled_assert(condition) \
    do { \
        while ( !(condition) ) { \
            static struct SDL_AssertData sdl_assert_data = { false, 0, #condition, NULL, 0, NULL, NULL }; \
            const SDL_AssertState sdl_assert_state = SDL_ReportAssertion(&amp;sdl_assert_data, SDL_FUNCTION, SDL_ASSERT_FILE, SDL_LINE); \
            if (sdl_assert_state == SDL_ASSERTION_RETRY) { \
                continue; /* go again. */ \
            } else if (sdl_assert_state == SDL_ASSERTION_BREAK) { \
                SDL_AssertBreakpoint(); \
            } \
            break; /* not retrying. */ \
        } \
    } while (SDL_NULL_WHILE_LOOP_CONDITION)</code></pre><h2>DESCRIPTION</h2>
<p>This isn't for direct use by apps, but this is the code that is inserted when an <b>SDL_assert</b> is enabled.</p>
<p>The <b>do {} while(0)</b> avoids dangling else problems:</p>

<dl> 
 
<dd> <pre>if (x) SDL_assert(y); else blah();
    </pre> </dd>
</dl>
<p>... without the do/while, the &quot;else&quot; could attach to this macro's &quot;if&quot;. We try to handle just the minimum we need here in a macro...the loop, the static vars, and break points. The heavy lifting is handled in <b>SDL_ReportAssertion</b>().</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>condition</i></dt> 
<dd>the condition to assert.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
