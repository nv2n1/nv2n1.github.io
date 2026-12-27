---
title: "SDL_HINT_FILE_DIALOG_DRIVER(3)"
name: "sdl_hint_file_dialog_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_file_dialog_driver/"
description: "SDL_HINT_FILE_DIALOG_DRIVER – A variable that specifies a dialog backend to use."
---

<p>SDL_HINT_FILE_DIALOG_DRIVER – A variable that specifies a dialog backend to use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_FILE_DIALOG_DRIVER "SDL_FILE_DIALOG_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>By default, SDL will try all available dialog backends in a reasonable order until it finds one that can work, but this hint allows the app or user to force a specific target.</p>
<p>If the specified target does not exist or is not available, the dialog-related function calls will fail.</p>
<p>This hint currently only applies to platforms using the generic &quot;Unix&quot; dialog implementation, but may be extended to more platforms in the future. Note that some Unix and Unix-like platforms have their own implementation, such as macOS and Haiku.</p>
<p>The variable can be set to the following values:</p>
<p>• NULL: Select automatically (default, all platforms)</p>
<p>• &quot;portal&quot;: Use XDG Portals through DBus (Unix only)</p>
<p>• &quot;zenity&quot;: Use the Zenity program (Unix only)</p>
<p>More options may be added in the future.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
