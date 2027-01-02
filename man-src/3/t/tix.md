---
title: "tix(3)"
name: "tix"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tix/"
description: "tix – Manipulate internal states of the Tix library"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tix - Manipulate internal states of the Tix library</p> <h2>SYNOPSIS</h2>
<pre><code>tix option ?arg arg ...?</code></pre><h2>CONFIGURATION OPTIONS</h2>
<p>This manual page descripts the <b>tix</b> command, which manipulates the internal states of the Tix library. If you're looking for a general introduction to the Tix library, please refer to the <b>TixIntro</b> manual page.</p>
<p>The Tix application context supports the following configuration options. Usually, these options are set using the X resource database, i.e., in the user's <b>.Xdefault</b> file. For example, to choose a different color scheme for the Tix widgets, these two lines can be added to the user's <b>.Xdefault</b> file:</p>
<p>*TixScheme: Gray *TixFontSet: 14Point</p><p>[<b>-binding</b> <i>binding</i>] This is an obsolete option. [<b>-debug</b> <i>debug</i>] Specifies whether the Tix widgets should run in debug mode. [<b>-fontset</b> <i>tixFontSet</i>] Specifies the fontset to use for the Tix widgets. Valid options are <b>WmDefault</b>, <b>TK</b>, <b>TkWin</b>, <b>12Point</b> and <b>14Point</b>. <b>TK</b> specifies that the standard TK fonts should be used. The default value is <b>WmDefault</b>. [<b>-scheme</b> <i>tixScheme</i>] Specifies the color scheme to use for the Tix widgets. Valid options are <b>WmDefault</b>, <b>TK</b>, <b>TkWin</b>, <b>Gray</b>, <b>Blue</b>, <b>Bisque</b>, <b>SGIGray</b> and <b>TixGray</b>. If you want the standard TK color scheme, you can use the value <b>TK</b>. The default value is <b>WmDefault</b>.
<br/> ' [<b>-schemepriority</b> <i>tixSchemePriority</i>] Specifies the priority level of the TK options set by th Tix schemes. Please refer to the TK <b>option(n)</b> manual page for a discussion of the priority level of Tix options. The default value is 79, which makes the Tix schemes at a higher priority than the settings in the .Xdefaults file. If you want to allow the Tix schemes to be overridden by the settings in the .Xdefaults file, you can set the following line in you .Xdefaults file: *TixSchemePriority: 21</p><h2>DESCRIPTION</h2>
<p>The <b>tix</b> command provides access to miscellaneous elements of Tix's internal state and the Tix <b>application context</b>. Most of the information manipulated by this command pertains to the application as a whole, or to a screen or display, rather than to a particular window. The command can take any of a number of different forms depending on the <i>option</i> argument. The legal forms are:</p>
<dl> 
<dt><b>tix addbitmapdir</b> <i>directory</i></dt> 
<dd>Tix maintains a list of directory under which which the <b>tix</b> <b>getimage</b> and <b>tix getbitmap</b> commands will search for image files. The standard bitmap directory is <b>$TIX_LIBRARY/bitmaps</b>. The <b>addbitmapdir</b> command adds <i>directory</i> into this list. By using this command, the image files of an applications can also be located using the <b>tix getimage</b> or <b>tix getbitmap</b> command.</dd> 
<dt><b>tix cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may be any of the options described in the <b>CONFIGURATION OPTIONS</b> section.</dd> 
<dt><b>tix configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the Tix application context. If no <i>option</i> is specified, returns a list describing all of the available options (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may be any of the options described in the <b>CONFIGURATION OPTIONS</b> section.</dd> 
<dt><b>tix filedialog </b>?<i>class</i>?</dt> 
<dd>Returns the file selection dialog that may be shared among different modules of this application. This command will create a file selection dialog widget when it is called the first time. This dialog will be returned by all subsequent calls to <b>tix filedialog</b>. An optional <i>class</i> parameter can be passed to specified what type of file selection dialog widget is desired. Possible options are <b>tixFileSelectDialog</b> or <b>tixExFileSelectDialog.</b></dd> 
<dt><b>tix getbitmap </b><i>name</i></dt> 
<dd>Locates a bitmap file of the name <i>name</i>.xpm or <i>name</i> in one of the bitmap directories (see the <b>addbitmapdir</b> command above). By using <b>tix getbitmap</b>, you can advoid hard coding the pathnames of the bitmap files in your application. When successful, it returns the complete pathname of the bitmap file, prefixed with the character <b>@</b>. The returned value can be used to configure the <b>-bitmap</b> option of the TK and Tix widgets.</dd> 
<dt><b>tix getimage </b><i>name</i></dt> 
<dd>Locates an image file of the name <i>name</i>.xpm, <i>name</i>.xbm or <i>name</i>.ppm in one of the bitmap directories (see the <b>addbitmapdir</b> command above). If more than one file with the same name (but different extensions) exist, then the image type is chosen according to the depth of the X display: xbm images are chosen on monochrome displays and color images are chosen on color displays. By using <b>tix getimage</b>, you can advoid hard coding the pathnames of the image files in your application. When successful, this command returns the name of the newly created image, which can be used to configure the <b>-image</b> option of the TK and Tix widgets.</dd> 
<dt><b>tix initstyle</b></dt> 
<dd>Init the style defaults for Tix. Prior to Tix 8.4 this was done by simply package requiring Tix, but this call is now required to explicitly use Tix style.</dd> 
<dt><b>tix option</b> ?<i>args ...</i>?</dt> 
<dd>Manipulates the options manitained by the Tix scheme mechanism. Available options are: active_bg active_fg bg bold_font dark1_bg dark1_fg dark2_bg dark2_fg disabled_fg fg fixed_font font inactive_bg inactive_fg input1_bg input2_bg italic_font light1_bg light1_fg light2_bg light2_fg menu_font output1_bg output2_bg select_bg select_fg selector The arguments to the <b>tix option</b> command can take the following form(s):</dd>
</dl> <dl> 
<dt><b>tix option get</b> <i>option</i></dt> 
<dd>Returns the current value of <i>option</i>.</dd>
</dl> <dl> 
<dt><b>tix resetoptions</b> <i>newScheme newFontSet</i> ?<i>newScmPrio</i>?</dt> 
<dd>Resets the scheme and fontset of the Tix application to <i>newScheme</i> and <i>newFontSet</i>, respectively. This affects only those widgets created <b>after</b> this call. Therefore, it is best to call the <b>resetoptions</b> command <b>before</b> the creation of any widgets in a Tix application. <p>The optional parameter <i>newScmPrio</i> can be given to reset the priority level of the TK options set by the Tix schemes.</p> </dd>
</dl> <h2>BUGS</h2>
<dl> 
<dt>[1]</dt> 
<dd>In this release of Tix, the following configuration options have been disabled. Assigning values to them will cause no effect: -binding -debug -fontset -scheme -schemepriority In addition, the following options to the <b>tix</b> command have been disabled. Invoking the <b>tix</b> command with these options will cause no effect: resetoptions</dd> 
<dt>[2]</dt> 
<dd>Because of the way TK handles the X option database, after tixwish has started up, it is not possible to reset the color schemes and font sets using the <b>tix config</b> command. Instead, the <b>tix</b> <b>resetoptions</b> command must be used.</dd>
</dl>
<p>The tk_setPalette command does not work very well under Tix. To use it, one must follow these steps:</p>
<p>tix resetoptions TK TK tk_setPalette lightblue</p> <h2>KEYWORDS</h2>
<p>file selection dialog</p>
