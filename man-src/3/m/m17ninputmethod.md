---
title: "m17nInputMethod(3)"
name: "m17ninputmethod"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ninputmethod/"
description: "m17nInputMethod_-_Input_Method_(ba – – API for Input method."
---

<p>m17nInputMethod_-_Input_Method_(ba – - API for Input method.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct MInputDriver Structure of input method driver. struct MInputMethod Structure of input method. struct MInputContext Structure of input context.</p><h3>Typedefs</h3><pre><code>typedef void(* MInputCallbackFunc) (MInputContext *ic, MSymbol command)
Type of input method callback functions.</code></pre><h3>Enumerations</h3><p>enum MInputCandidatesChanged { MINPUT_CANDIDATES_LIST_CHANGED = 1, MINPUT_CANDIDATES_INDEX_CHANGED = 2, MINPUT_CANDIDATES_SHOW_CHANGED = 4, MINPUT_CANDIDATES_CHANGED_MAX } Bit-masks to specify how candidates of input method is changed. "</p><h3>Variables</h3><p>MSymbol Minput_method Symbol whose name is 'input-method'. MInputDriver minput_default_driver The default driver for internal input methods. MInputDriver * minput_driver The driver for internal input methods. MSymbol Minput_driver</p><h3>Variables: Predefined symbols for callback commands. &lt;br&gt;</h3><p>These are the predefined symbols that are used as the COMMAND argument of callback functions of an input method driver (see MInputDriver::callback_list).</p><p>Most of them do not require extra argument nor return any value; exceptions are these:</p><p>Minput_get_surrounding_text: When a callback function assigned for this command is called, the first element of MInputContext::plist has key Minteger and the value specifies which portion of the surrounding text should be retrieved. If the value is positive, it specifies the number of characters following the current cursor position. If the value is negative, the absolute value specifies the number of characters preceding the current cursor position. If the value is zero, it means that the caller just wants to know if the surrounding text is currently supported or not.</p><p>If the surrounding text is currently supported, the callback function must set the key of this element to Mtext and the value to the retrieved M-text. The length of the M-text may be shorter than the requested number of characters, if the available text is not that long. The length can be zero in the worst case. Or, the length may be longer if an application thinks it is more efficient to return that length.</p><p>If the surrounding text is not currently supported, the callback function should return without changing the first element of MInputContext::plist.</p><p>Minput_delete_surrounding_text: When a callback function assigned for this command is called, the first element of MInputContext::plist has key Minteger and the value specifies which portion of the surrounding text should be deleted in the same way as the case of Minput_get_surrounding_text. The callback function must delete the specified text. It should not alter MInputContext::plist.</p><p>MSymbol Minput_preedit_start MSymbol Minput_preedit_done MSymbol Minput_preedit_draw MSymbol Minput_status_start MSymbol Minput_status_done MSymbol Minput_status_draw MSymbol Minput_candidates_start MSymbol Minput_candidates_done MSymbol Minput_candidates_draw MSymbol Minput_set_spot MSymbol Minput_toggle MSymbol Minput_reset MSymbol Minput_get_surrounding_text MSymbol Minput_delete_surrounding_text</p><h3>Variables: Predefined symbols for special input events.</h3><p>These are the predefined symbols that are used as the KEY argument of minput_filter().</p><p>MSymbol Minput_focus_out MSymbol Minput_focus_in MSymbol Minput_focus_move</p><h3>Variables: Predefined symbols used in input method information. &lt;br&gt;</h3><p>MSymbol Minherited MSymbol Mcustomized MSymbol Mconfigured</p><h3>Functions</h3><pre><code>MInputMethod * minput_open_im (MSymbol language, MSymbol name, void *arg)
Open an input method. void minput_close_im (MInputMethod *im)
Close an input method. MInputContext * minput_create_ic (MInputMethod *im, void *arg)
Create an input context. void minput_destroy_ic (MInputContext *ic)
Destroy an input context. int minput_filter (MInputContext *ic, MSymbol key, void *arg)
Filter an input key. int minput_lookup (MInputContext *ic, MSymbol key, void *arg, MText *mt)
Look up a text produced in the input context. void minput_set_spot (MInputContext *ic, int x, int y, int ascent, int descent, int fontsize, MText *mt, int pos)
Set the spot of the input context. void minput_toggle (MInputContext *ic)
Toggle input method. void minput_reset_ic (MInputContext *ic)
Reset an input context. MPlist * minput_get_title_icon (MSymbol language, MSymbol name)
Get title and icon filename of an input method. MText * minput_get_description (MSymbol language, MSymbol name)
Get description text of an input method. MPlist * minput_get_command (MSymbol language, MSymbol name, MSymbol command)
int minput_config_command (MSymbol language, MSymbol name, MSymbol command, MPlist *keyseqlist)
MPlist * minput_get_variable (MSymbol language, MSymbol name, MSymbol variable)
int minput_config_variable (MSymbol language, MSymbol name, MSymbol variable, MPlist *value)
Configure the value of an input method variable. char * minput_config_file ()
Get the name of per-user customization file. int minput_save_config (void)
Save configurations in per-user customization file. MPlist * minput_list (MSymbol language)</code></pre><h3>Obsolete functions</h3><p>MPlist * minput_get_variables (MSymbol language, MSymbol name) int minput_set_variable (MSymbol language, MSymbol name, MSymbol variable, void *value) Set the initial value of an input method variable. MPlist * minput_get_commands (MSymbol language, MSymbol name) Get information about input method commands. int minput_assign_command_keys (MSymbol language, MSymbol name, MSymbol command, MPlist *keyseq) Assign a key sequence to an input method command (obsolete). MPlist * minput_parse_im_names (MText *mt) Parse input method names. int minput_callback (MInputContext *ic, MSymbol command) Call a callback function.</p><h2>Detailed Description</h2>
<p>API for Input method.</p>

<p>An input method is an object to enable inputting various characters. An input method is identified by a pair of symbols, LANGUAGE and NAME. This pair decides an input method driver of the input method. An input method driver is a set of functions for handling the input method. There are two kinds of input methods; internal one and foreign one.</p>

<dl> 
<dt>•</dt> 
<dd>Internal Input Method</dd>
</dl>
<p>An internal input method has non Mnil<b> LANGUAGE, and its body is defined in the m17n database by the tag &lt;Minput_method, LANGUAGE, NAME&gt;. For this kind of input methods, the m17n library uses two predefined input method drivers, one for CUI use and the other for GUI use. Those drivers utilize the input processing engine provided by the m17n library itself. The m17n database may provide input methods that are not limited to a specific language. The database uses Mt</b> as LANGUAGE of those input methods.</p>
<p>An internal input method accepts an input key which is a symbol associated with an input event. As there is no way for the m17n<b> library</b> to know how input events are represented in an application program, an application programmer has to convert an input event to an input key by himself. See the documentation of the function <b>minput_event_to_key()</b> for the detail.</p>
<dl> 
<dt>•</dt> 
<dd>Foreign Input Method A foreign input method has Mnil<b> LANGUAGE, and its body is defined in an external resource (e.g. XIM of X Window System). For this kind of input methods, the symbol NAME must have a property of key </b><b>Minput_driver</b><b>, and the value must be a pointer to an input method driver. Therefore, by preparing a proper driver, any kind of input method can be treated in the framework of the m17n</b><b> library</b><b>.</b></dd>
</dl>
<p>For convenience, the m17n-X library provides an input method driver that enables the input style of OverTheSpot for XIM, and stores <b>Minput_driver</b> property of the symbol Mxim<b> with a pointer to the driver. See the documentation of m17n GUI API for the detail.</b></p>
<p>PROCESSING FLOW</p>
<p>The typical processing flow of handling an input method is:</p>

<ul> <li>open an input method</li> <li>create an input context for the input method</li> <li>filter an input key</li> <li>look up a produced text in the input context  </li>
</ul> <h2>Data Structure Documentation</h2> <h3>MInputDriver</h3>
<p>Structure of input method driver.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int(* MInputDriver::open_im) (</b><b>MInputMethod</b><b> *im)</b><b></b></p>

<p>Open an input method. This function opens the input method <b>im</b>. It is called from the function <b>minput_open_im()</b> after all member of <b>im</b> but &lt;info&gt; set. If opening <b>im</b> succeeds, it returns 0. Otherwise, it returns -1. The function can setup <b>im-&gt;info</b> to keep various information that is referred by the other driver functions.</p>

<p><b>void(* MInputDriver::close_im) (</b><b>MInputMethod</b><b> *im)</b><b></b></p>

<p>Close an input method. This function closes the input method <b>im</b>. It is called from the function <b>minput_close_im()</b>. It frees all memory allocated for <b>im-&gt;info</b> (if any) after finishing all the tasks of closing the input method. But, the other members of <b>im</b> should not be touched.</p>

<p><b>int(* MInputDriver::create_ic) (</b><b>MInputContext</b><b> *ic)</b><b></b></p>

<p>Create an input context. This function creates the input context <b>ic</b>. It is called from the function <b>minput_create_ic()</b> after all members of <b>ic</b> but &lt;info&gt; are set. If creating <b>ic</b> succeeds, it returns 0. Otherwise, it returns -1. The function can setup <b>ic-&gt;info</b> to keep various information that is referred by the other driver functions.</p>

<p><b>void(* MInputDriver::destroy_ic) (</b><b>MInputContext</b><b> *ic)</b><b></b></p>

<p>Destroy an input context. This function is called from the function <b>minput_destroy_ic()</b> and destroys the input context <b>ic</b>. It frees all memory allocated for <b>ic-&gt;info</b> (if any) after finishing all the tasks of destroying the input method. But, the other members of <b>ic</b> should not be touched.</p>

<p><b>int(* MInputDriver::filter) (</b><b>MInputContext</b><b> *ic, MSymbol key, void *arg)</b><b></b></p>

<p>Filter an input key. This function is called from the function <b>minput_filter()</b> and filters an input key. <b>key</b> and <b>arg</b> are the same as what given to <b>minput_filter()</b>.</p>
<p>The task of the function is to handle <b>key</b>, update the internal state of <b>ic</b>. If <b>key</b> is absorbed by the input method and no text is produced, it returns 1. Otherwise, it returns 0.</p>
<p>It may update <b>ic-&gt;status</b>, <b>ic-&gt;preedit</b>, <b>ic-&gt;cursor_pos</b>, <b>ic-&gt;ncandidates</b>, <b>ic-&gt;candidates</b>, and <b>ic-&gt;produced</b> if that is necessary for the member &lt;callback&gt;.</p>
<p>The meaning of <b>arg</b> depends on the input method river. See the documentation of minput_default_driver<b> and minput_gui_driver</b> for instance.</p>

<p><b>int(* MInputDriver::lookup) (</b><b>MInputContext</b><b> *ic, MSymbol key, void *arg, </b><b>MText</b><b> *mt)</b><b></b></p>

<p>Lookup a produced text in an input context. It is called from the function <b>minput_lookup()</b> and looks up a produced text in the input context <b>ic</b>. This function concatenate a text produced by the input key <b>key</b> (if any) to M-text <b>mt</b>. If <b>key</b> was correctly handled by the input method of <b>ic</b>, it returns 0. Otherwise, it returns 1.</p>
<p>The meaning of <b>arg</b> depends on the input method driver. See the documentation of minput_default_driver<b> and minput_gui_driver</b> for instance.</p>

<p><b></b><b>MPlist</b><b>* MInputDriver::callback_list</b><b></b></p>

<p>List of callback functions. List of callback functions. Keys are one of <b>Minput_preedit_start</b>, <b>Minput_preedit_draw</b>, <b>Minput_preedit_done</b>, <b>Minput_status_start</b>, <b>Minput_status_draw</b>, <b>Minput_status_done</b>, <b>Minput_candidates_start</b>, <b>Minput_candidates_draw</b>, <b>Minput_candidates_done</b>, <b>Minput_set_spot</b>, <b>Minput_toggle</b>, <b>Minput_reset</b>, <b>Minput_get_surrounding_text</b>, <b>Minput_delete_surrounding_text</b>. Values are functions of type <b>MInputCallbackFunc</b>.</p>

 <h3>MInputMethod</h3>
<p>Structure of input method.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>MSymbol MInputMethod::language</b> Which language this input method is for. The value is Mnil<b> if the input method is foreign.</b></p>

<p><b>MSymbol MInputMethod::name</b> Name of the input method. If the input method is foreign, it must has a property of key Minput_driver<b> and the value must be a pointer to a proper input method driver.</b></p>

<p><b></b><b>MInputDriver</b><b> MInputMethod::driver</b><b></b> <b>Input method driver of the input method.</b></p>
<p><b>void* MInputMethod::arg</b> The argument given to <b>minput_open_im()</b>.</p>
<p><b>void* MInputMethod::info</b> Pointer to extra information that &lt;driver&gt;.open_im() setups.</p>

 <h3>MInputContext</h3>
<p>Structure of input context.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b></b><b>MInputMethod</b><b>* MInputContext::im</b><b></b> <b>Backward pointer to the input method. It is set up by the function </b><b>minput_create_ic()</b><b>.</b></p>

<p><b></b><b>MText</b><b>* MInputContext::produced</b><b></b> <b>M-text produced by the input method. It is set up by the function </b><b>minput_filter()</b><b> .</b></p>

<p><b>void* MInputContext::arg</b> Argument given to the function <b>minput_create_ic()</b>.</p>
<p><b>int MInputContext::active</b> Flag telling whether the input context is currently active or inactive. The value is set to 1 (active) when the input context is created. It is toggled by the function <b>minput_toggle()</b>.</p>

<p><b>int MInputContext::x</b> X and Y coordinate of the spot.</p>
<p><b>int MInputContext::y</b></p>

<p><b>int MInputContext::ascent</b> Ascent and descent pixels of the line of the spot.</p>
<p><b>int MInputContext::descent</b></p>

<p><b>int MInputContext::fontsize</b> Font size for preedit text in 1/10 point.</p>
<p><b></b><b>MText</b><b>* MInputContext::mt</b><b></b> <b>M-text at the spot, or NULL.</b></p>
<p><b>int MInputContext::pos</b> Character position in &lt;mt&gt; at the spot.</p>
<p><b>struct { ... } MInputContext::spot</b> Spot location and size of the input context.</p>
<p><b>void* MInputContext::info</b> The usage of the following members depends on the input method driver. The descriptions below are for the driver of an internal input method. They are set by the function &lt;im&gt;-&gt;driver.filter(). <br/> Pointer to extra information that &lt;im&gt;-&gt;driver.create_ic() setups. It is used to record the internal state of the input context.</p>

<p><b></b><b>MText</b><b>* MInputContext::status</b><b></b> <b>M-text describing the current status of the input context.</b></p>

<p><b>int MInputContext::status_changed</b> The function &lt;im&gt;-&gt;driver.filter() sets the value to 1 when it changes &lt;status&gt;.</p>

<p><b></b><b>MText</b><b>* MInputContext::preedit</b><b></b> <b>M-text containing the current preedit text. The function &lt;im&gt;-&gt;driver.filter() sets the value.</b></p>

<p><b>int MInputContext::preedit_changed</b> The function &lt;im&gt;-&gt;driver.filter() sets the value to 1 when it changes &lt;preedit&gt;.</p>

<p><b>int MInputContext::cursor_pos</b> Cursor position of &lt;preedit&gt;.</p>
<p><b>int MInputContext::cursor_pos_changed</b> The function &lt;im&gt;-&gt;driver.filter() sets the value to 1 when it changes &lt;cursor_pos&gt;.</p>

<p><b></b><b>MPlist</b><b>* MInputContext::candidate_list</b><b></b> <b>Plist of the current candidate groups. Each element is an M-text or a plist. If an element is an M-text (i.e. the key is Mtext), candidates in that group are characters in the M-text. If it is a plist (i.e. the key is Mplist), each element is an M-text, and candidates in that group are those M-texts.</b></p>

<p><b>int MInputContext::candidate_index</b> Index number of the currently selected candidate in all the candidates. The index of the first candidate is 0. If the number is 8, and the first candidate group contains 7 candidates, the currently selected candidate is the second element of the second candidate group.</p>

<p><b>int MInputContext::candidate_from</b> Start and the end positions of the preedit text where &lt;candidate_list&gt; corresponds to.</p>

<p><b>int MInputContext::candidate_to</b></p>

<p><b>int MInputContext::candidate_show</b> Flag telling whether the current candidate group must be shown or not. The function &lt;im&gt;-&gt;driver.filter() sets the value to 1 when an input method required to show candidates, and sets the value to 0 otherwise.</p>

<p><b>int MInputContext::candidates_changed</b> The function &lt;im&gt;-&gt;driver.filter() sets the value to bitwise OR of enum<b> MInputCandidatesChanged</b> when it changed any of the above members (&lt;candidate_XXX&gt;), and sets the value to 0 otherwise.</p>

<p><b></b><b>MPlist</b><b>* MInputContext::plist</b><b></b> <b>Plist that can be freely used by &lt;im&gt;-&gt;driver functions. The driver of internal input method uses it to exchange extra arguments and result for callback functions. The function &lt;im&gt;-&gt;driver.create_ic() sets this to an empty plist, and the function &lt;im&gt;-&gt;driver.destroy_ic() frees it by using </b><b>m17n_object_unref()</b><b>.</b></p>

 <h2>Typedef Documentation</h2> <h3>typedef void(* MInputCallbackFunc) (<b>MInputContext</b> *ic, MSymbol command)</h3>
<p>Type of input method callback functions. This is the type of callback functions called from input method drivers. <b>ic</b> is a pointer to an input context, <b>command</b> is a name of callback for which the function is called.</p>
 <h2>Enumeration Type Documentation</h2> <h3>enum <b>MInputCandidatesChanged</b></h3>
<p>Bit-masks to specify how candidates of input method is changed.</p>

<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>MINPUT_CANDIDATES_LIST_CHANGED </i><b></b><i></i></dt> 
 
<dt><b></b><i>MINPUT_CANDIDATES_INDEX_CHANGED </i><b></b><i></i></dt> 
 
<dt><b></b><i>MINPUT_CANDIDATES_SHOW_CHANGED </i><b></b><i></i></dt> 
 
<dt><b></b><i>MINPUT_CANDIDATES_CHANGED_MAX </i><b></b><i></i></dt> 

</dl> <h2>Variable Documentation</h2> <h3>MSymbol Minput_method</h3>
<p>Symbol whose name is 'input-method'.</p> <h3>MSymbol Minput_preedit_start</h3> <h3>MSymbol Minput_preedit_done</h3> <h3>MSymbol Minput_preedit_draw</h3> <h3>MSymbol Minput_status_start</h3> <h3>MSymbol Minput_status_done</h3> <h3>MSymbol Minput_status_draw</h3> <h3>MSymbol Minput_candidates_start</h3> <h3>MSymbol Minput_candidates_done</h3> <h3>MSymbol Minput_candidates_draw</h3> <h3>MSymbol Minput_set_spot</h3> <h3>MSymbol Minput_toggle</h3> <h3>MSymbol Minput_reset</h3> <h3>MSymbol Minput_get_surrounding_text</h3> <h3>MSymbol Minput_delete_surrounding_text</h3> <h3>MSymbol Minput_focus_out</h3> <h3>MSymbol Minput_focus_in</h3> <h3>MSymbol Minput_focus_move</h3> <h3>MSymbol Minherited</h3>
<p>These are the predefined symbols describing status of input method command and variable, and are used in a return value of <b>minput_get_command()</b> and <b>minput_get_variable()</b>.</p>
 <h3>MSymbol Mcustomized</h3> <h3>MSymbol Mconfigured</h3> <h3><b>MInputDriver</b> minput_default_driver</h3>
<p>The default driver for internal input methods. The variable <b>minput_default_driver</b> is the default driver for internal input methods.</p>
<p>The member <b>MInputDriver::open_im()</b> searches the m17n database for an input method that matches the tag &lt; <b>Minput_method</b>, <b>language</b>, <b>name&gt;</b> and loads it.</p>
<p>The member <b>MInputDriver::callback_list()</b> is NULL<b>. Thus, it is programmers responsibility to set it to a plist of proper callback functions. Otherwise, no feedback information (e.g. preedit text) can be shown to users.</b></p>
<p>The macro <b>M17N_INIT()</b> sets the variable <b>minput_driver</b> to the pointer to this driver so that all internal input methods use it.</p>
<p>Therefore, unless minput_driver<b> is set differently, the driver dependent arguments </b><b>arg</b><b> of the functions whose name begins with 'minput_' are all ignored.</b></p>
 <h3><b>MInputDriver</b>* minput_driver</h3>
<p>The driver for internal input methods. The variable <b>minput_driver</b> is a pointer to the input method driver that is used by internal input methods. The macro <b>M17N_INIT()</b> initializes it to a pointer to <b>minput_default_driver</b> if &lt;m17n<i></i>.h&gt; is included.</p>
 <h3>MSymbol Minput_driver</h3>
<p>The variable <b>Minput_driver</b> is a symbol for a foreign input method. See <b>foreign input method</b> for the detail.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>Function Documentation</h2> <h3><b>MPlist</b>* minput_get_variables (MSymbol language, MSymbol name)</h3>
<pre>@brief Get a list of variables of an input method (obsolete).
This function is obsolete.  Use minput_get_variable() instead.
The minput_get_variables() function returns a plist (#MPlist) of
variables used to control the behavior of the input method
specified by @b language and @b name.  The plist is @e well-formed
(@ref m17nPlist) of the following format:
</pre>

<pre>    (VARNAME (DOC-MTEXT DEFAULT-VALUE [ VALUE ... ] )
     VARNAME (DOC-MTEXT DEFAULT-VALUE [ VALUE ... ] )
     ...)
</pre>

<pre>@c VARNAME is a symbol representing the variable name.
@c DOC-MTEXT is an M-text describing the variable.
@c DEFAULT-VALUE is the default value of the variable.  It is a
symbol, integer, or M-text.
@c VALUEs (if any) specifies the possible values of the variable.
If @c DEFAULT-VALUE is an integer, @c VALUE may be a plist (@c FROM
@c TO), where @c FROM and @c TO specifies a range of possible
values.
For instance, suppose an input method has the variables:
@li name:intvar, description:&quot;value is an integer&quot;,
     initial value:0, value-range:0..3,10,20
@li name:symvar, description:&quot;value is a symbol&quot;,
     initial value:nil, value-range:a, b, c, nil
@li name:txtvar, description:&quot;value is an M-text&quot;,
     initial value:empty text, no value-range (i.e. any text)
Then, the returned plist is as follows.
</pre>

<pre>    (intvar (&quot;value is an integer&quot; 0 (0 3) 10 20)
     symvar (&quot;value is a symbol&quot; nil a b c nil)
     txtvar (&quot;value is an M-text&quot; &quot;&quot;))
</pre>

<pre>@par Return value:
If the input method uses any variables, a pointer to #MPlist is
returned.  As the plist is kept in the library, the caller must not
modify nor free it.  If the input method does not use any
variable, @c NULL is returned.   
</pre> <h3>int minput_set_variable (MSymbol language, MSymbol name, MSymbol variable, void * value)</h3>
<p>Set the initial value of an input method variable. The <b>minput_set_variable()</b> function sets the initial value of input method variable <b>variable</b> to <b>value</b> for the input method specified by <b>language</b> and <b>name</b>.</p>
<p>By default, the initial value is 0.</p>
<p>This setting gets effective in a newly opened input method.</p>
<p><b>RETURN VALUE</b></p>

<p>If the operation was successful, 0 is returned. Otherwise -1 is returned, and <b>merror_code</b> is set to MERROR_IM<b>.</b></p> <h3><b>MPlist</b>* minput_get_commands (MSymbol language, MSymbol name)</h3>
<p>Get information about input method commands. The <b>minput_get_commands()</b> function returns information about input method commands of the input method specified by <b>language</b> and <b>name</b>. An input method command is a pseudo key event to which one or more actual input key sequences are assigned.</p>
<p>There are two kinds of commands, global and local. Global commands are used by multiple input methods for the same purpose, and have global key assignments. Local commands are used only by a specific input method, and have only local key assignments.</p>
<p>Each input method may locally change key assignments for global commands. The global key assignment for a global command is effective only when the current input method does not have local key assignments for that command.</p>
<p>If <b>name</b> is <b>Mnil</b>, information about global commands is returned. In this case <b>language</b> is ignored.</p>
<p>If <b>name</b> is not <b>Mnil</b>, information about those commands that have local key assignments in the input method specified by <b>language</b> and <b>name</b> is returned.</p>
<p><b>RETURN VALUE</b></p>

<p>If no input method commands are found, this function returns NULL<b>.</b></p>
<p>Otherwise, a pointer to a plist is returned. The key of each element in the plist is a symbol representing a command, and the value is a plist of the form COMMAND-INFO described below.</p>
<p>The first element of COMMAND-INFO has the key <b>Mtext</b>, and the value is an M-text describing the command.</p>
<p>If there are no more elements, that means no key sequences are assigned to the command. Otherwise, each of the remaining elements has the key <b>Mplist</b>, and the value is a plist whose keys are <b>Msymbol</b> and values are symbols representing input keys, which are currently assigned to the command.</p>
<p>As the returned plist is kept in the library, the caller must not modify nor free it.</p>
 <h3>int minput_assign_command_keys (MSymbol language, MSymbol name, MSymbol command, <b>MPlist</b> * keyseq)</h3>
<p>Assign a key sequence to an input method command (obsolete). This function is obsolete. Use <b>minput_config_command()</b> instead.</p>
<p>The <b>minput_assign_command_keys()</b> function assigns input key sequence <b>keyseq</b> to input method command <b>command</b> for the input method specified by <b>language</b> and <b>name</b>. If <b>name</b> is <b>Mnil</b>, the key sequence is assigned globally no matter what <b>language</b> is. Otherwise the key sequence is assigned locally.</p>
<p>Each element of <b>keyseq</b> must have the key <b>msymbol</b> and the value must be a symbol representing an input key.</p>
<p><b>keyseq</b> may be NULL<b>, in which case, all assignments are deleted globally or locally.</b></p>
<p>This assignment gets effective in a newly opened input method.</p>
<p><b>RETURN VALUE</b></p>

<p>If the operation was successful, 0 is returned. Otherwise -1 is returned, and <b>merror_code</b> is set to MERROR_IM<b>.</b></p> <h3><b>MPlist</b>* minput_parse_im_names (<b>MText</b> * mt)</h3>
<p>Parse input method names. The <b>minput_parse_im_names()</b> function parses M-text <b>mt</b> and returns a list of input method names. Input method names in <b>mt</b> must be separated by comma (','). Input methods whose language is <b>Mt</b> can be specified by its name only (i.e. just 'latn-post' instead of 't-latn-post').</p>
<p><b>RETURN VALUE</b></p>

<p>The <b>minput_parse_im_names()</b> returns a plist of which elements are plist of LANGUAGE and NAME of input methods as below: ((LANGUAGE1 NAME1) (LANGUAGE2 NAME2) ...) Both LANGUAGEn and NAMEn are symbols. LANGUAGEn is <b>Mt</b> if the corresponding input method is not limited to a specific language. If a specified input method doesn't exist, the corresponding element in the above plist is a sub-part of <b>mt</b> for that non-existing input method name. For instance, if 'symbol,unknown,unicode' is specified as <b>mt</b> and 'unknown' doesn't exist, the return value is: ((t symbol) 'unknown' (t unicode))</p> <h3>int minput_callback (<b>MInputContext</b> * ic, MSymbol command)</h3>
<p>Call a callback function. The <b>minput_callback()</b> functions calls a callback function <b>command</b> assigned for the input context <b>ic</b>. The caller must set specific elements in <b>ic-&gt;plist</b> if the callback function requires.</p>
<p><b>RETURN VALUE</b></p>

<p>If there exists a specified callback function, 0 is returned. Otherwise -1 is returned. By side effects, <b>ic-&gt;plist</b> may be modified.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
