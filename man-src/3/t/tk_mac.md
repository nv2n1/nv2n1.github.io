---
title: "tk_mac(3)"
name: "tk_mac"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_mac/"
description: "tk::mac – Access Mac-Specific Functionality on macOS from Tk"
---

<p>tk::mac – Access Mac-Specific Functionality on macOS from Tk</p> <h2>SYNOPSIS</h2>
<pre><code>::tk::mac::DoScriptFile
::tk::mac::DoScriptText
::tk::mac::ShowPreferences
::tk::mac::OpenApplication
::tk::mac::ReopenApplication
::tk::mac::OpenDocument file...
::tk::mac::PrintDocument file...
::tk::mac::Quit
::tk::mac::OnHide
::tk::mac::OnShow
::tk::mac::ShowHelp
::tk::mac::PerformService
::tk::mac::LaunchURL URL...
::tk::mac::GetAppPath
::tk::mac::standardAboutPanel
::tk::mac::useCompatibilityMetrics boolean
::tk::mac::CGAntialiasLimit limit
::tk::mac::antialiasedtext number
::tk::mac::useThemedToplevel boolean
::tk::mac::iconBitmap name width height -kind value
</code></pre><h2>EVENT HANDLER CALLBACKS</h2>
<p>The Aqua/macOS application environment defines a number of additional events that applications should respond to. These events are mapped by Tk to calls to commands in the <b>::tk::mac</b> namespace; unless otherwise noted, if the command is absent, no action will be taken.</p>
<dl> 
<dt><b>::tk::mac::DoScriptFile</b></dt> 
<dd>The default Apple Event handler for AEDoScriptHandler. This command executes a Tcl file when an AppleScript sends a “do script” command to Wish with a file path as a parameter.</dd> 
<dt><b>::tk::mac::DoScriptText</b></dt> 
<dd>The default Apple Event handler for AEDoScriptHandler. This command executes Tcl code when an AppleScript sends a “do script” command to Wish with Tcl code or a Tcl procedure as a parameter.</dd> 
<dt><b>::tk::mac::ShowPreferences</b></dt> 
<dd>The default Apple Event handler for kAEShowPreferences, “pref”. The application menu “Preferences” menu item is only enabled when this proc is defined. Typically this command is used to wrap a specific own preferences command, which pops up a preferences window. Something like:</dd>
</dl>  <pre>proc ::tk::mac::ShowPreferences {} {
    setPref
}</pre> <dl> 
<dt><b>::tk::mac::OpenApplication</b></dt> 
<dd>If a proc of this name is defined, this proc fill fire when your application is initially opened. It is the default Apple Event handler for kAEOpenApplication, “oapp”.</dd> 
<dt><b>::tk::mac::ReopenApplication</b></dt> 
<dd>If a proc of this name is defined it is the default Apple Event handler for kAEReopenApplication, “rapp”, the Apple Event sent when your application is opened when it is already running (e.g. by clicking its icon in the Dock). Here is a sample that raises a minimized window when the Dock icon is clicked:</dd>
</dl>  <pre>proc ::tk::mac::ReopenApplication {} {
    if {[wm state .] eq &quot;withdrawn&quot;} {
        wm state . normal
    } else {
        wm deiconify .
    }
    raise .
}</pre> <dl> 
<dt><b>::tk::mac::OpenDocument </b><i>file...</i></dt> 
<dd>If a proc of this name is defined it is the default Apple Event handler for kAEOpenDocuments, “odoc”, the Apple Event sent when your application is asked to open one or more documents (e.g., by drag &amp; drop onto the app or by opening a document of a type associated to the app). The proc should take as arguments paths to the files to be opened, like so:</dd>
</dl>  <pre>proc ::tk::mac::OpenDocument {args} {
    foreach f $args {my_open_document $f}
}</pre> <dl> 
<dt><b>::tk::mac::PrintDocument </b><i>file...</i></dt> 
<dd>If a proc of this name is defined it is the default Apple Event handler for kAEPrintDocuments, “pdoc”, the Apple Event sent when your application is asked to print a document. It takes a single absolute file path as an argument.</dd> 
<dt><b>::tk::mac::Quit</b></dt> 
<dd>If a proc of this name is defined it is the default Apple Event handler for kAEQuitApplication, “quit”, the Apple Event sent when your application is asked to be quit, e.g. via the quit menu item in the application menu, the quit menu item in the Dock menu, or during a logout/restart/shutdown etc. If this is not defined, <b>exit</b> is called instead.</dd> 
<dt><b>::tk::mac::OnHide</b></dt> 
<dd>If defined, this is called when your application receives a kEventAppHidden event, e.g. via the hide menu item in the application or Dock menus.</dd> 
<dt><b>::tk::mac::OnShow</b></dt> 
<dd>If defined, this is called when your application receives a kEventAppShown event, e.g. via the show all menu item in the application menu, or by clicking the Dock icon of a hidden application.</dd> 
<dt><b>::tk::mac::ShowHelp</b></dt> 
<dd>Customizes behavior of Apple Help menu; if this procedure is not defined, the platform-specific standard Help menu item “YourApp Help” performs the default Cocoa action of showing the Help Book configured in the application's Info.plist (or displaying an alert if no Help Book is set).</dd> 
<dt><b>::tk::mac::PerformService</b></dt> 
<dd>Executes a Tcl procedure called from the macOS “Services” menu in the Application menu item. The “Services” menu item allows for inter-application communication; data from one application, such as selected text, can be sent to another application for processing, for example to Safari as a search item for Google, or to TextEdit to be appended to a file. An example of the proc is below, and should be rewritten in an application script for customization:</dd>
</dl>  <pre>proc ::tk::mac::PerformService {} {
    set data [clipboard get]
    $w insert end $data
}</pre><p>Note that the mechanism for retrieving the data is from the clipboard; there is no other supported way to obtain the data. If the Services process is not desired, the NSServices keys can be deleted from the application's Info.plist file. The underlying code supporting this command also allows the text, entry and ttk::entry widgets to access services from other applications via the Services menu. The NSPortName key in Wish's Info.plist file is currently set as “Wish” ; if a developer changes the name of the Wish executable to something
<br/> else, this key should be modified with the same name.</p><dl> 
<dt><b>::tk::mac::LaunchURL </b><i>URL...</i></dt> 
<dd>If defined, launches a URL within Tk. This would be used if a Tk application wants to handle a URL itself, such as displaying data from an RSS feed, rather than launching a default application to handle the URL, although it can defined as such. Wish includes a stub URL scheme of “foo://” in the CFBundleURLSchemes key of its Info.plist file; this should be customized for the specific URL scheme the developer wants to support.</dd> 
<dt><b>::tk::mac::GetAppPath</b></dt> 
<dd>Returns the current applications's file path.</dd>
</dl> <h2>ADDITIONAL DIALOGS</h2>
<p>Aqua/macOS defines additional dialogs that applications should support.</p>
<dl> 
<dt><b>::tk::mac::standardAboutPanel</b></dt> 
<dd>Brings the standard Cocoa about panel to the front with information filled in from the application bundle files. The panel displays the application icon and the values associated to the info.plist keys named CFBundleName, CFBundleShortVersionString, NSAboutPanelOptionVersion and NSHumanReadableCopyright. If a file named <i>Credits.html</i> or <i>Credits.rtf</i> exists in the bundle's Resources directory then its contents will be displayed in a scrolling text box at the bottom of the dialog. See the documentation for -[NSApplication orderFrontStandardAboutPanelWithOptions:] for more details. A hook is also provided for a custom About dialog. If a Tcl proc named tkAboutDialog is defined in the main interpreter then that procedure will be called instead of opening the standardAboutPanel.</dd>
</dl> <h2>SYSTEM CONFIGURATION</h2>
<p>There are a number of additional global configuration options that control the details of how Tk renders by default.</p>
<dl> 
<dt><b>::tk::mac::useCompatibilityMetrics </b><i>boolean</i></dt> 
<dd>Preserves compatibility with older Tk/Aqua metrics; set to <b>false</b> for more native spacing.</dd> 
<dt><b>::tk::mac::CGAntialiasLimit </b><i>limit</i></dt> 
<dd>Sets the antialiasing limit; lines thinner that <i>limit</i> pixels will not be antialiased. Integer, set to 0 by default, making all lines be antialiased.</dd> 
<dt><b>::tk::mac::antialiasedtext </b><i>number</i></dt> 
<dd>Sets anti-aliased text. Controls text antialiasing, possible values for <i>number</i> are -1 (default, use system default for text AA), 0 (no text AA), 1 (use text AA).</dd> 
<dt><b>::tk::mac::useThemedToplevel </b><i>boolean</i></dt> 
<dd>Sets toplevel windows to draw with the modern grayish/ pinstripe Mac background. Equivalent to configuring the toplevel with “<b>-background systemWindowHeaderBackground</b>”, or to using a <b>ttk::frame</b>.</dd>
</dl> <h2>SUPPORT COMMANDS</h2>
<dl> 
<dt><b>::tk::mac::iconBitmap </b><i>name width height -kind value</i></dt> 
<dd>Renders native icons and bitmaps in Tk applications (including any image file readable by NSImage). A native bitmap name is interpreted as follows (in order):</dd>
</dl> <ul> <li>predefined builtin 32x32 icon name (<b>stop</b>, <b>caution</b>, <b>document</b>, etc.)</li> <li><i>name</i>, as defined by <b>tk::mac::iconBitmap</b></li> <li>NSImage named image name</li> <li>NSImage url string</li> <li>4-char OSType of IconServices icon</li>
</ul>
<p>The <i>width</i> and <i>height</i> arguments to <b>tk::mac::iconBitmap</b> define the dimensions of the image to create, and <i>-kind</i> must be one of:</p>
<dl> 
<dt><b>-file</b></dt> 
<dd>icon of file at given path</dd> 
<dt><b>-fileType</b></dt> 
<dd>icon of given file type</dd> 
<dt><b>-osType</b></dt> 
<dd>icon of given 4-char OSType file type</dd> 
<dt><b>-systemType</b></dt> 
<dd>icon for given IconServices 4-char OSType</dd> 
<dt><b>-namedImage</b></dt> 
<dd>named NSImage for given name</dd> 
<dt><b>-imageFile</b></dt> 
<dd>image at given path</dd>
</dl> <h2>SEE ALSO</h2>
<p>bind(3tk), wm(3tk)</p> <h2>KEYWORDS</h2>
<p>about dialog, antialiasing, Apple event, icon, NSImage</p>
