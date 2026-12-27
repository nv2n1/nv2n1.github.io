---
title: "SDL_StartTextInputWithProperties(3)"
name: "sdl_starttextinputwithproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_starttextinputwithproperties/"
description: "SDL_StartTextInputWithProperties – Start accepting Unicode text input events in a window, with properties describing the input."
---

<p>SDL_StartTextInputWithProperties – Start accepting Unicode text input events in a window, with properties describing the input.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_StartTextInputWithProperties(SDL_Window *window, SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>This function will enable text input <b></b>(<b>SDL_EVENT_TEXT_INPUT</b> and <b>SDL_EVENT_TEXT_EDITING</b> events) in the specified window. Please use this function paired with <b>SDL_StopTextInput</b>().</p>
<p>Text input events are not received by default.</p>
<p>On some platforms using this function shows the screen keyboard and/or activates an IME, which can prevent some key press events from being passed through.</p>
<p>These are the supported properties:</p>
<p>• <b>SDL_PROP_TEXTINPUT_TYPE_NUMBER</b> - an <b>SDL_TextInputType</b> value that describes text being input, defaults to <b>SDL_TEXTINPUT_TYPE_TEXT</b>.</p>
<p>• <b>SDL_PROP_TEXTINPUT_CAPITALIZATION_NUMBER</b> - an <b>SDL_Capitalization</b> value that describes how text should be capitalized, defaults to <b>SDL_CAPITALIZE_SENTENCES</b> for normal text entry, <b>SDL_CAPITALIZE_WORDS</b> for <b>SDL_TEXTINPUT_TYPE_TEXT_NAME</b>, and <b>SDL_CAPITALIZE_NONE</b> for e-mail addresses, usernames, and passwords.</p>
<p>• <b>SDL_PROP_TEXTINPUT_AUTOCORRECT_BOOLEAN</b> - true to enable auto completion and auto correction, defaults to true.</p>
<p>• <b>SDL_PROP_TEXTINPUT_MULTILINE_BOOLEAN</b> - true if multiple lines of text are allowed. This defaults to true if <b>SDL_HINT_RETURN_KEY_HIDES_IME</b> is &quot;0&quot; or is not set, and defaults to false if <b>SDL_HINT_RETURN_KEY_HIDES_IME</b> is &quot;1&quot;.</p>
<p>On Android you can directly specify the input type:</p>
<p>• <b>SDL_PROP_TEXTINPUT_ANDROID_INPUTTYPE_NUMBER</b> - the text input type to use, overriding other properties. This is documented at https://developer.android.com/reference/android/text/InputType</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to enable text input.</dd> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetTextInputArea</b>(3), <b>SDL_StartTextInput</b>(3), <b>SDL_StopTextInput</b>(3), <b>SDL_TextInputActive</b>(3)</p>
