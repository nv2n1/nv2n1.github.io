---
title: "m17nInputMethodWin(3)"
name: "m17ninputmethodwin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ninputmethodwin/"
description: "m17nInputMethodWin_-_Input_Method_( – – Input method support on window systems."
---

<p>m17nInputMethodWin_-_Input_Method_( – - Input method support on window systems.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct MInputGUIArgIC Type of the argument to the function minput_create_ic(). struct MInputXIMArgIM Structure pointed to by the argument arg of the function minput_open_im(). struct MInputXIMArgIC Structure pointed to by the argument arg of the function minput_create_ic().</p><h3>Functions</h3><p>MSymbol minput_event_to_key (MFrame *frame, void *event) Convert an event to an input key.</p><h3>Variables</h3><p>MInputDriver minput_gui_driver Input driver for internal input methods on window systems. MSymbol Mxim Symbol of the name 'xim'.</p><h2>Detailed Description</h2>
<p>Input method support on window systems.</p>
<p>The input driver minput_gui_driver<b> is provided for internal input methods that is useful on window systems. It displays preedit text and status text at the inputting spot. See the documentation of minput_gui_driver</b> for more details.</p>
<p>In the m17n-X library, the foreign input method of name Mxim<b> is provided. It uses XIM (X Input Method) as a background input engine. The symbol Mxim</b> has a property Minput_driver<b> whose value is a pointer to the input driver minput_xim_driver</b>. See the documentation of minput_xim_driver<b> for more details.</b></p>
 <h2>Data Structure Documentation</h2> <h3>MInputGUIArgIC</h3>
<p>Type of the argument to the function <b>minput_create_ic()</b>.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b></b><b>MFrame</b><b>* MInputGUIArgIC::frame</b><b></b> <b>Frame of the client.</b></p>
<p><b></b><b>MDrawWindow</b><b> MInputGUIArgIC::client</b><b></b> <b>Window on which to display the preedit and status text.</b></p>
<p><b></b><b>MDrawWindow</b><b> MInputGUIArgIC::focus</b><b></b> <b>Window that the input context has a focus on.</b></p>
 <h3>MInputXIMArgIM</h3>
<p>Structure pointed to by the argument <b>arg</b> of the function <b>minput_open_im()</b>.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>Display* MInputXIMArgIM::display</b> The meaning of the following four members are the same as arguments to XOpenIM(). <br/> Display of the client.</p>
<p><b>XrmDatabase MInputXIMArgIM::db</b> Pointer to the X resource database.</p>
<p><b>char* MInputXIMArgIM::res_class</b> Full class name of the application.</p>
<p><b>char* MInputXIMArgIM::res_name</b> Full resource name of the application.</p>
<p><b>char* MInputXIMArgIM::locale</b> Locale name under which an XIM is opened.</p>
<p><b>char* MInputXIMArgIM::modifier_list</b> Arguments to XSetLocaleModifiers().</p>
 <h3>MInputXIMArgIC</h3>
<p>Structure pointed to by the argument <b>arg</b> of the function <b>minput_create_ic()</b>.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>XIMStyle MInputXIMArgIC::input_style</b> Used as the arguments of XCreateIC<b> following XNInputStyle</b>. If this is zero, ( XIMPreeditNothing<b> | XIMStatusNothing</b>) is used, and &lt;preedit_attrs&gt; and &lt;status_attrs&gt; are set to NULL<b>.</b></p>

<p><b>Window MInputXIMArgIC::client_win</b> Used as the argument of XCreateIC<b> following XNClientWindow</b>.</p>
<p><b>Window MInputXIMArgIC::focus_win</b> Used as the argument of XCreateIC<b> following XNFocusWindow</b>.</p>
<p><b>XVaNestedList MInputXIMArgIC::preedit_attrs</b> If non- NULL<b>, used as the argument of XCreateIC</b> following XNPreeditAttributes<b>.</b></p>

<p><b>XVaNestedList MInputXIMArgIC::status_attrs</b> If non- NULL<b>, used as the argument of XCreateIC</b> following XNStatusAttributes<b>.</b></p>

 <h2>Variable Documentation</h2> <h3><b>MInputDriver</b> minput_gui_driver</h3>
<p>Input driver for internal input methods on window systems. The input driver minput_gui_driver<b> is for internal input methods to be used on window systems.</b></p>
<p>It creates sub-windows for a preedit text and a status text, and displays them at the input spot set by the function <b>minput_set_spot()</b>.</p>
<p>The macro <b>M17N_INIT()</b> set the variable minput_driver<b> to the pointer to this driver so that all internal input methods use it.</b></p>
<p>Therefore, unless minput_driver<b> is changed from the default, the driver dependent arguments to the functions whose name begin with minput_ must are treated as follows.</b></p>
<p>The argument <b>arg</b> of the function <b>minput_open_im()</b> is ignored.</p>
<p>The argument <b>arg</b> of the function <b>minput_create_ic()</b> must be a pointer to the structure <b>MInputGUIArgIC</b>. See the documentation of <b>MInputGUIArgIC</b> for more details.</p>
<p>If the argument <b>key</b> of function <b>minput_filter()</b> is Mnil<b>, the argument </b><b>arg</b><b> must be a pointer to the object of type XEvent</b><b>. In that case, </b><b>key</b><b> is generated from </b><b>arg</b><b>.</b></p>
<p>The argument <b>arg</b> of the function <b>minput_lookup()</b> must be the same one as that of the function <b>minput_filter()</b>.</p>
 <h3>MSymbol Mxim</h3>
<p>Symbol of the name 'xim'. The variable Mxim is a symbol of name 'xim'. It is a name of the input method driver <b>minput_xim_driver</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
