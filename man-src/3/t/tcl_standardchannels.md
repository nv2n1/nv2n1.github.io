---
title: "tcl_standardchannels(3)"
name: "tcl_standardchannels"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_standardchannels/"
description: "Tcl_StandardChannels – How the Tcl library deals with the standard channels"
---

<p>Tcl_StandardChannels – How the Tcl library deals with the standard channels</p>

 <h2>DESCRIPTION</h2>
<p>This page explains the initialization and use of standard channels in the Tcl library.</p>
<p>The term <i>standard channels</i> comes out of the Unix world and refers to the three channels automatically opened by the OS for each new application. They are <b>stdin</b>, <b>stdout</b> and <b>stderr</b>. The first is the standard input an application can read from, the other two refer to writable channels, one for regular output and the other for error messages.</p>
<p>Tcl generalizes this concept in a cross-platform way and exposes standard channels to the script level.</p> <h3>APPLICATION PROGRAMMING INTERFACES</h3>
<p>The public API procedures dealing directly with standard channels are <b>Tcl_GetStdChannel</b> and <b>Tcl_SetStdChannel</b>. Additional public APIs to consider are <b>Tcl_RegisterChannel</b>, <b>Tcl_CreateChannel</b> and <b>Tcl_GetChannel</b>.</p> <h2>INITIALIZATION OF TCL STANDARD CHANNELS</h2>
<p>Standard channels are initialized by the Tcl library in three cases: when explicitly requested, when implicitly required before returning channel information, or when implicitly required during registration of a new channel.</p>
<p>These cases differ in how they handle unavailable platform- specific standard channels. (A channel is not “available” if it could not be successfully opened; for example, in a Tcl application run as a Windows NT service.)</p>
<dl> 
<dt>1)</dt> 
<dd>A single standard channel is initialized when it is explicitly specified in a call to <b>Tcl_SetStdChannel</b>. The states of the other standard channels are unaffected.</dd>
</dl> <p>Missing platform-specific standard channels do not matter here. This approach is not available at the script level.</p> <dl> 
<dt>2)</dt> 
<dd>All uninitialized standard channels are initialized to platform-specific default values:</dd>
</dl> <dl> 
<dt>(a)</dt> 
<dd>when open channels are listed with <b>Tcl_GetChannelNames</b> (or the <b>file channels</b> script command), or</dd> 
<dt>(b)</dt> 
<dd>when information about any standard channel is requested with a call to <b>Tcl_GetStdChannel</b>, or with a call to <b>Tcl_GetChannel</b> which specifies one of the standard names (<b>stdin</b>, <b>stdout</b> and <b>stderr</b>).</dd>
</dl>
<p>In case of missing platform-specific standard channels, the Tcl standard channels are considered as initialized and then immediately closed. This means that the first three Tcl channels then opened by the application are designated as the Tcl standard channels.</p> <dl> 
<dt>3)</dt> 
<dd>All uninitialized standard channels are initialized to platform-specific default values when a user-requested channel is registered with <b>Tcl_RegisterChannel</b>.</dd>
</dl>
<p>In case of unavailable platform-specific standard channels the channel whose creation caused the initialization of the Tcl standard channels is made a normal channel. The next three Tcl channels opened by the application are designated as the Tcl standard channels. In other words, of the first four Tcl channels opened by the application the second to fourth are designated as the Tcl standard channels.</p> <h2>RE-INITIALIZATION OF TCL STANDARD CHANNELS</h2>
<p>Once a Tcl standard channel is initialized through one of the methods above, closing this Tcl standard channel will cause the next call to <b>Tcl_CreateChannel</b> to make the new channel the new standard channel, too. If more than one Tcl standard channel was closed <b>Tcl_CreateChannel</b> will fill the empty slots in the order <b>stdin</b>, <b>stdout</b> and <b>stderr</b>.</p>
<p><b>Tcl_CreateChannel</b> will not try to reinitialize an empty slot if that slot was not initialized before. It is this behavior which enables an application to employ method 1 of initialization, i.e. to create and designate their own Tcl standard channels.</p> <h2>SHELL-SPECIFIC DETAILS</h2> <h3>tclsh</h3>
<p>The Tcl shell (or rather the function <b>Tcl_Main</b>, which forms the core of the shell's implementation) uses method 2 to initialize the standard channels.</p> <h3>wish</h3>
<p>The windowing shell (or rather the function <b>Tk_MainEx</b>, which forms the core of the shell's implementation) uses method 1 to initialize the standard channels (See <b>Tk_InitConsoleChannels</b>) on non-Unix platforms. On Unix platforms, <b>Tk_MainEx</b> implicitly uses method 2 to initialize the standard channels.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_createchannel/">Tcl_CreateChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_registerchannel/">Tcl_RegisterChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_getchannel/">Tcl_GetChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_getstdchannel/">Tcl_GetStdChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_setstdchannel/">Tcl_SetStdChannel</a>(3tcl), <a href="/docs/linux/man/3-tk_initconsolechannels/">Tk_InitConsoleChannels</a>(3tk), <a href="/docs/linux/man/1-tclsh/">tclsh</a>(1), <a href="/docs/linux/man/1-wish/">wish</a>(1), <a href="/docs/linux/man/3-tcl_main/">Tcl_Main</a>(3tcl), Tk_MainEx(3tk)</p> <h2>KEYWORDS</h2>
<p>standard channels</p>
