---
title: "WWW::Selenium(3)"
name: "www-selenium"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-selenium/"
description: "WWW::Selenium – Perl Client for the Selenium Remote Control test tool"
---

<p>WWW::Selenium – Perl Client for the Selenium Remote Control test tool</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Selenium;
    my $sel = WWW::Selenium-&gt;new( host =&gt; "localhost",
                                  port =&gt; 4444,
                                  browser =&gt; "*iexplore",
                                  browser_url =&gt; "http://www.google.com",
                                );
    $sel-&gt;start;
    $sel-&gt;open("http://www.google.com");
    $sel-&gt;type("q", "hello world");
    $sel-&gt;click("btnG");
    $sel-&gt;wait_for_page_to_load(5000);
    print $sel-&gt;get_title;
    $sel-&gt;stop;</code></pre><h2>DESCRIPTION</h2>
<p>Selenium Remote Control (SRC) is a test tool that allows you to write automated web application UI tests in any programming language against any HTTP website using any mainstream JavaScript-enabled browser. SRC provides a Selenium Server, which can automatically start/stop/control any supported browser. It works by using Selenium Core, a pure-HTML+JS library that performs automated tasks in JavaScript; the Selenium Server communicates directly with the browser using AJAX (XmlHttpRequest).</p>
<p>&lt;http://www.openqa.org/selenium-rc/&gt;</p>
<p>This module sends commands directly to the Server using simple HTTP GET/POST requests. Using this module together with the Selenium Server, you can automatically control any supported browser.</p>
<p>To use this module, you need to have already downloaded and started the Selenium Server. (The Selenium Server is a Java application.)</p> <h3>Element Locators</h3>
<p>Element Locators tell Selenium which HTML element a command refers to.The format of a locator is:</p>
<dl> 
<dt><i>locatorType</i><b>=</b><i>argument</i></dt> 

</dl>
<p>We support the following strategies for locating elements:</p>
<ul> <li><b>identifier</b>=<i>id</i>: Select the element with the specified @id attribute. If no match isfound, select the first element whose @name attribute is <i>id</i>.(This is normally the default; see below.)</li> <li><b>id</b>=<i>id</i>:Select the element with the specified @id attribute.</li> <li><b>name</b>=<i>name</i>:Select the first element with the specified @name attribute.</li>
</ul> <ul> <li>username</li> <li>name=username</li>
</ul> <p>The name may optionally be followed by one or more <i>element-filters</i>, separated from the name by whitespace. If the <i>filterType</i> is not specified, <b>value</b> is assumed.</p>
<dl> 
<dt>•</dt> 
<dd>name=flavour value=chocolate</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>dom</b>=<i>javascriptExpression</i>: Find an element by evaluating the specified string. This allows you to traverse the HTML Document ObjectModel using JavaScript. Note that you must not return a value in this string; simply make it the last expression in the block.</dd>
</dl> <ul> <li>dom=document.forms['myForm'].myDropdown</li> <li>dom=document.images[56]</li> <li>dom=function <b>foo()</b> { return document.links[1]; }; <b>foo()</b>;</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>xpath</b>=<i>xpathExpression</i>: Locate an element using an XPath expression.</dd>
</dl> <ul> <li>xpath=//img[@alt='The image alt text']</li> <li>xpath=//table[@id='table1']//tr[4]/td[2]</li> <li>xpath=//a[contains(@href,'#id1')]</li> <li>xpath=//a[contains(@href,'#id1')]/@class</li> <li>xpath=(//table[@class='stylee'])//th[<b>text()</b>='theHeaderText']/../td</li> <li>xpath=//input[@name='name2' and @value='yes']</li> <li>xpath=//*[<b>text()</b>=&quot;right&quot;]</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>link</b>=<i>textPattern</i>:Select the link (anchor) element which contains text matching thespecified <i>pattern</i>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>link=The link text</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>css</b>=<i>cssSelectorSyntax</i>:Select the element using css selectors. Please refer to http://www.w3.org/TR/REC-CSS2/selector.html (CSS2 selectors), http://www.w3.org/TR/2001/CR-css3-selectors-20011113/ (CSS3 selectors) for more information. You can also check the TestCssLocators test in the selenium test suite for an example of usage, which is included in the downloaded selenium core package.</dd>
</dl> <ul> <li>css=a[href=&quot;#id3&quot;]</li> <li>css=span#firstChild + span</li>
</ul> <p>Currently the css selector locator supports all css1, css2 and css3 selectors except namespace in css3, some pseudo classes(:nth-of-type, :nth-last-of-type, :first-of-type, :last-of-type, :only-of-type, :visited, :hover, :active, :focus, :indeterminate) and pseudo elements(::first-line, ::first-letter, ::selection, ::before, ::after).</p> <dl> 
<dt>•</dt> 
<dd><b>ui</b>=<i>uiSpecifierString</i>:Locate an element by resolving the UI specifier string to another locator, and evaluating it. See the http://svn.openqa.org/fisheye/browse/~raw,r=trunk/selenium/trunk/src/main/resources/core/scripts/ui-doc.html (Selenium UI-Element Reference) for more details.</dd>
</dl> <ul> <li>ui=<b>loginPages::loginButton()</b></li> <li>ui=settingsPages::toggle(label=Hide Email)</li> <li>ui=forumPages::postBody(index=2)//a[2]</li>
</ul> 
<p>Without an explicit locator prefix, Selenium uses the following defaultstrategies:</p>
<ul> <li><b>dom</b>, for locators starting with &quot;document.&quot;</li> <li><b>xpath</b>, for locators starting with &quot;//&quot;</li> <li><b>identifier</b>, otherwise</li>
</ul> <h3>Element Filters</h3>
<p>Element filters can be used with a locator to refine a list of candidate elements. They are currently used only in the 'name' element-locator.</p>
<p>Filters look much like locators, ie.</p>
<dl> 
<dt><i>filterType</i><b>=</b><i>argument</i></dt> 

</dl>
<p>Supported element-filters are:</p>
<dl> 
<dt><b>value=</b><i>valuePattern</i></dt> 
<dd>Matches elements based on their values. This is particularly useful for refining a list of similarly-named toggle-buttons.</dd> 
<dt><b>index=</b><i>index</i></dt> 
<dd>Selects a single element based on its position in the list (offset from zero).</dd>
</dl> <h3>String-match Patterns</h3>
<p>Various Pattern syntaxes are available for matching string values:</p>
<ul> <li><b>glob:</b><i>pattern</i>:Match a string against a &quot;glob&quot; (aka &quot;wildmat&quot;) pattern. &quot;Glob&quot; is akind of limited regular-expression syntax typically used in command-lineshells. In a glob pattern, &quot;*&quot; represents any sequence of characters, and &quot;?&quot;represents any single character. Glob patterns match against the entirestring.</li> <li><b>regexp:</b><i>regexp</i>:Match a string using a regular-expression. The full power of JavaScriptregular-expressions is available.</li> <li><b>regexpi:</b><i>regexpi</i>:Match a string using a case-insensitive regular-expression.</li> <li><b>exact:</b><i>string</i>:Match a string exactly, verbatim, without any of that fancy wildcardstuff.</li>
</ul>
<p>If no pattern prefix is specified, Selenium assumes that it's a &quot;glob&quot;pattern.</p>
<p>For commands that return multiple values (such as verifySelectOptions),the string being matched is a comma-separated list of the return values,where both commas and backslashes in the values are backslash-escaped.When providing a pattern, the optional matching syntax (i.e. glob,regexp, etc.) is specified once, as usual, at the beginning of thepattern.</p> <h3>METHODS</h3>
<p>The following methods are available:</p>
<dl> 
<dt>$sel = WWW::Selenium-&gt;new( %args )</dt> 
<dd>Constructs a new &quot;WWW::Selenium&quot; object, specifying a Selenium Server host/port, a command to launch the browser, and a starting URL for the browser. <p>Options:</p> </dd>
</dl> <ul> <li>&quot;host&quot; <p>host is the host name on which the Selenium Server resides.</p> </li> <li>&quot;port&quot; <p>port is the port on which the Selenium Server is listening.</p> </li> <li>&quot;browser_url&quot; <p>browser_url is the starting URL including just a domain name. We'll start the browser pointing at the Selenium resources on this URL, e.g. &quot;http://www.google.com&quot; would send the browser to &quot;http://www.google.com/selenium-server/SeleneseRunner.html&quot;</p> </li> <li>&quot;browser&quot; or &quot;browser_start_command&quot; <p>This is the command string used to launch the browser, e.g. &quot;*firefox&quot;, &quot;*iexplore&quot; or &quot;/usr/bin/firefox&quot;</p> <p>This option may be any one of the following:</p> </li>
</ul> <ul> <li>&quot;*firefox [absolute path]&quot; <p>Automatically launch a new Firefox process using a custom Firefox profile. This profile will be automatically configured to use the Selenium Server as a proxy and to have all annoying prompts (&quot;save your password?&quot; &quot;forms are insecure&quot; &quot;make Firefox your default browser?&quot; disabled. You may optionally specify an absolute path to your firefox executable, or just say &quot;*firefox&quot;. If no absolute path is specified, we'll look for firefox.exe in a default location (normally c:\program files\mozilla firefox\firefox.exe), which you can override by setting the Java system property &quot;firefoxDefaultPath&quot; to the correct path to Firefox.</p> </li> <li>&quot;*iexplore [absolute path]&quot; <p>Automatically launch a new Internet Explorer process using custom Windows registry settings. This process will be automatically configured to use the Selenium Server as a proxy and to have all annoying prompts (&quot;save your password?&quot; &quot;forms are insecure&quot; &quot;make Firefox your default browser?&quot; disabled. You may optionally specify an absolute path to your iexplore executable, or just say &quot;*iexplore&quot;. If no absolute path is specified, we'll look for iexplore.exe in a default location (normally c:\program files\internet explorer\iexplore.exe), which you can override by setting the Java system property &quot;iexploreDefaultPath&quot; to the correct path to Internet Explorer.</p> </li> <li>&quot;/path/to/my/browser [other arguments]&quot; <p>You may also simply specify the absolute path to your browser executable, or use a relative path to your executable (which we'll try to find on your path). <b>Warning:</b> If you specify your own custom browser, it's up to you to configure it correctly. At a minimum, you'll need to configure your browser to use the Selenium Server as a proxy, and disable all browser-specific prompting.</p> </li>
</ul> 
<ul> <li>&quot;auto_stop&quot; <p>Defaults to true, and will attempt to close the browser if the object goes out of scope and stop hasn't been called.</p> </li> <li>&quot;keep_alive&quot; <p>Number of connections LWP should cache. This is just a minor speed improvement. Defaults to 5.</p> </li> <li>&quot;http_method&quot;&gt; <p>Choose which HTTP method should be used for requests to the Selenium server. Only GET and POST are supported.</p> </li>
</ul> 
<dl> 
<dt>$sel-&gt;pause($timeout)</dt> 
<dd>Waits $timeout milliseconds (default: 1 second)</dd> 
<dt>$sel-&gt;click($locator)</dt> 
<dd>Clicks on a link, button, checkbox or radio button. If the click actioncauses a new page to load (like a link usually does), callwaitForPageToLoad.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;double_click($locator)</dt> 
<dd>Double clicks on a link, button, checkbox or radio button. If the double click actioncauses a new page to load (like a link usually does), callwaitForPageToLoad.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;context_menu($locator)</dt> 
<dd>Simulates opening the context menu for the specified element (as might happen if the user &quot;right-clicked&quot; on the element).</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;click_at($locator, $coord_string)</dt> 
<dd>Clicks on a link, button, checkbox or radio button. If the click actioncauses a new page to load (like a link usually does), callwaitForPageToLoad.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$coord_string is specifies the x,y position (i.e. - 10,20) of the mouse event relative to the element returned by the locator.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;double_click_at($locator, $coord_string)</dt> 
<dd>Doubleclicks on a link, button, checkbox or radio button. If the actioncauses a new page to load (like a link usually does), callwaitForPageToLoad.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$coord_string is specifies the x,y position (i.e. - 10,20) of the mouse event relative to the element returned by the locator.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;context_menu_at($locator, $coord_string)</dt> 
<dd>Simulates opening the context menu for the specified element (as might happen if the user &quot;right-clicked&quot; on the element).</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$coord_string is specifies the x,y position (i.e. - 10,20) of the mouse event relative to the element returned by the locator.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;fire_event($locator, $event_name)</dt> 
<dd>Explicitly simulate an event, to trigger the corresponding &quot;on<i>event</i>&quot;handler.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$event_name is the event name, e.g. &quot;focus&quot; or &quot;blur&quot;</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;focus($locator)</dt> 
<dd>Move the focus to the specified element; for example, if the element is an input field, move the cursor to that field.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;key_press($locator, $key_sequence)</dt> 
<dd>Simulates a user pressing and releasing a key.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$key_sequence is Either be a string(&quot;\&quot; followed by the numeric keycode of the key to be pressed, normally the ASCII value of that key), or a single character. For example: &quot;w&quot;, &quot;\119&quot;.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>shift_key_down()</b></dt> 
<dd>Press the shift key and hold it down until <b>doShiftUp()</b> is called or a new page is loaded.</dd> 
<dt>$sel-&gt;<b>shift_key_up()</b></dt> 
<dd>Release the shift key.</dd> 
<dt>$sel-&gt;<b>meta_key_down()</b></dt> 
<dd>Press the meta key and hold it down until <b>doMetaUp()</b> is called or a new page is loaded.</dd> 
<dt>$sel-&gt;<b>meta_key_up()</b></dt> 
<dd>Release the meta key.</dd> 
<dt>$sel-&gt;<b>alt_key_down()</b></dt> 
<dd>Press the alt key and hold it down until <b>doAltUp()</b> is called or a new page is loaded.</dd> 
<dt>$sel-&gt;<b>alt_key_up()</b></dt> 
<dd>Release the alt key.</dd> 
<dt>$sel-&gt;<b>control_key_down()</b></dt> 
<dd>Press the control key and hold it down until <b>doControlUp()</b> is called or a new page is loaded.</dd> 
<dt>$sel-&gt;<b>control_key_up()</b></dt> 
<dd>Release the control key.</dd> 
<dt>$sel-&gt;key_down($locator, $key_sequence)</dt> 
<dd>Simulates a user pressing a key (without releasing it yet).</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$key_sequence is Either be a string(&quot;\&quot; followed by the numeric keycode of the key to be pressed, normally the ASCII value of that key), or a single character. For example: &quot;w&quot;, &quot;\119&quot;.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;key_up($locator, $key_sequence)</dt> 
<dd>Simulates a user releasing a key.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$key_sequence is Either be a string(&quot;\&quot; followed by the numeric keycode of the key to be pressed, normally the ASCII value of that key), or a single character. For example: &quot;w&quot;, &quot;\119&quot;.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_over($locator)</dt> 
<dd>Simulates a user hovering a mouse over the specified element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_out($locator)</dt> 
<dd>Simulates a user moving the mouse pointer away from the specified element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_down($locator)</dt> 
<dd>Simulates a user pressing the left mouse button (without releasing it yet) onthe specified element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_down_right($locator)</dt> 
<dd>Simulates a user pressing the right mouse button (without releasing it yet) onthe specified element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_down_at($locator, $coord_string)</dt> 
<dd>Simulates a user pressing the left mouse button (without releasing it yet) atthe specified location.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$coord_string is specifies the x,y position (i.e. - 10,20) of the mouse event relative to the element returned by the locator.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_down_right_at($locator, $coord_string)</dt> 
<dd>Simulates a user pressing the right mouse button (without releasing it yet) atthe specified location.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$coord_string is specifies the x,y position (i.e. - 10,20) of the mouse event relative to the element returned by the locator.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_up($locator)</dt> 
<dd>Simulates the event that occurs when the user releases the mouse button (i.e., stopsholding the button down) on the specified element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_up_right($locator)</dt> 
<dd>Simulates the event that occurs when the user releases the right mouse button (i.e., stopsholding the button down) on the specified element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_up_at($locator, $coord_string)</dt> 
<dd>Simulates the event that occurs when the user releases the mouse button (i.e., stopsholding the button down) at the specified location.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$coord_string is specifies the x,y position (i.e. - 10,20) of the mouse event relative to the element returned by the locator.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_up_right_at($locator, $coord_string)</dt> 
<dd>Simulates the event that occurs when the user releases the right mouse button (i.e., stopsholding the button down) at the specified location.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$coord_string is specifies the x,y position (i.e. - 10,20) of the mouse event relative to the element returned by the locator.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_move($locator)</dt> 
<dd>Simulates a user pressing the mouse button (without releasing it yet) onthe specified element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;mouse_move_at($locator, $coord_string)</dt> 
<dd>Simulates a user pressing the mouse button (without releasing it yet) onthe specified element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$coord_string is specifies the x,y position (i.e. - 10,20) of the mouse event relative to the element returned by the locator.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;type($locator, $value)</dt> 
<dd>Sets the value of an input field, as though you typed it in. Can also be used to set the value of combo boxes, check boxes, etc. In these cases,value should be the value of the option selected, not the visible text.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$value is the value to type</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;type_keys($locator, $value)</dt> 
<dd>Simulates keystroke events on the specified element, as though you typed the value key-by-key. This is a convenience method for calling keyDown, keyUp, keyPress for every character in the specified string;this is useful for dynamic UI widgets (like auto-completing combo boxes) that require explicit key events. <p>Unlike the simple &quot;type&quot; command, which forces the specified value into the page directly, this commandmay or may not have any visible effect, even in cases where typing keys would normally have a visible effect.For example, if you use &quot;typeKeys&quot; on a form element, you may or may not see the results of what you typed inthe field.</p> <p>In some cases, you may need to use the simple &quot;type&quot; command to set the value of the field and then the &quot;typeKeys&quot; command tosend the keystroke events corresponding to what you just typed.</p> </dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$value is the value to type</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;set_speed($value)</dt> 
<dd>Set execution speed (i.e., set the millisecond length of a delay which will follow each selenium operation). By default, there is no such delay, i.e.,the delay is 0 milliseconds.</dd>
</dl> <dl> 
<dt>$value is the number of milliseconds to pause after operation</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_speed()</b></dt> 
<dd>Get execution speed (i.e., get the millisecond length of the delay following each selenium operation). By default, there is no such delay, i.e.,the delay is 0 milliseconds.See also setSpeed.</dd>
</dl> <dl> 
<dt>Returns the execution speed in milliseconds.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;check($locator)</dt> 
<dd>Check a toggle-button (checkbox/radio)</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;uncheck($locator)</dt> 
<dd>Uncheck a toggle-button (checkbox/radio)</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;select($select_locator, $option_locator)</dt> 
<dd>Select an option from a drop-down using an option locator. Option locators provide different ways of specifying options of an HTMLSelect element (e.g. for selecting a specific option, or for assertingthat the selected option satisfies a specification). There are severalforms of Select Option Locator.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>label</b>=<i>labelPattern</i>:matches options based on their labels, i.e. the visible text. (Thisis the default.)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>label=regexp:^[Oo]ther</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>value</b>=<i>valuePattern</i>:matches options based on their values.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>value=other</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>id</b>=<i>id</i>:matches options based on their ids.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>id=option1</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>index</b>=<i>index</i>:matches an option based on its index (offset from zero).</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>index=2</dd>
</dl>  <p>If no option locator prefix is provided, the default behaviour is to match on <b>label</b>.</p>
<dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 
 
<dt>$option_locator is an option locator (a label by default)</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;add_selection($locator, $option_locator)</dt> 
<dd>Add a selection to the set of selected options in a multi-select element using an option locator.@see #doSelect for details of option locators</dd>
</dl> <dl> 
<dt>$locator is an element locator identifying a multi-select box</dt> 
 
<dt>$option_locator is an option locator (a label by default)</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;remove_selection($locator, $option_locator)</dt> 
<dd>Remove a selection from the set of selected options in a multi-select element using an option locator.@see #doSelect for details of option locators</dd>
</dl> <dl> 
<dt>$locator is an element locator identifying a multi-select box</dt> 
 
<dt>$option_locator is an option locator (a label by default)</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;remove_all_selections($locator)</dt> 
<dd>Unselects all of the selected options in a multi-select element.</dd>
</dl> <dl> 
<dt>$locator is an element locator identifying a multi-select box</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;submit($form_locator)</dt> 
<dd>Submit the specified form. This is particularly useful for forms withoutsubmit buttons, e.g. single-input &quot;Search&quot; forms.</dd>
</dl> <dl> 
<dt>$form_locator is an element locator for the form you want to submit</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;open($url)</dt> 
<dd>Opens an URL in the test frame. This accepts both relative and absoluteURLs.The &quot;open&quot; command waits for the page to load before proceeding,ie. the &quot;AndWait&quot; suffix is implicit.<i>Note</i>: The URL must be on the same domain as the runner HTMLdue to security restrictions in the browser (Same Origin Policy). If youneed to open an URL on another domain, use the Selenium Server to start anew browser session on that domain.</dd>
</dl> <dl> 
<dt>$url is the URL to open; may be relative or absolute</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;open_window($url, $window_id)</dt> 
<dd>Opens a popup window (if a window with that ID isn't already open).After opening the window, you'll need to select it using the selectWindowcommand. This command can also be a useful workaround for bug SEL-339. In some cases, Selenium will be unable to intercept a call to window.open (if the call occurs during or before the &quot;onLoad&quot; event, for example).In those cases, you can force Selenium to notice the open window's name by using the Selenium openWindow command, usingan empty (blank) url, like this: openWindow(&quot;&quot;, &quot;myFunnyWindow&quot;).</dd>
</dl> <dl> 
<dt>$url is the URL to open, which can be blank</dt> 
 
<dt>$window_id is the JavaScript window ID of the window to select</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;select_window($window_id)</dt> 
<dd>Selects a popup window using a window locator; once a popup window has been selected, allcommands go to that window. To select the main window again, use nullas the target. Window locators provide different ways of specifying the window object:by title, by internal JavaScript &quot;name,&quot; or by JavaScript variable.</dd>
</dl> <ul> <li><b>title</b>=<i>My Special Window</i>:Finds the window using the text that appears in the title bar. Be careful;two windows can share the same title. If that happens, this locator willjust pick one.</li> <li><b>name</b>=<i>myWindow</i>:Finds the window using its internal JavaScript &quot;name&quot; property. This is the second parameter &quot;windowName&quot; passed to the JavaScript method window.open(url, windowName, windowFeatures, replaceFlag)(which Selenium intercepts).</li> <li><b>var</b>=<i>variableName</i>:Some pop-up windows are unnamed (anonymous), but are associated with a JavaScript variable name in the currentapplication window, e.g. &quot;window.foo = window.open(url);&quot;. In those cases, you can open the window using&quot;var=foo&quot;.</li>
</ul> <p>If no window locator prefix is provided, we'll try to guess what you mean like this:</p>
<p>1.) if windowID is null, (or the string &quot;null&quot;) then it is assumed the user is referring to the original window instantiated by the browser).</p>
<p>2.) if the value of the &quot;windowID&quot; parameter is a JavaScript variable name in the current application window, then it is assumedthat this variable contains the return value from a call to the JavaScript window.<b>open()</b> method.</p>
<p>3.) Otherwise, selenium looks in a hash it maintains that maps string names to window &quot;names&quot;.</p>
<p>4.) If <i>that</i> fails, we'll try looping over all of the known windows to try to find the appropriate &quot;title&quot;.Since &quot;title&quot; is not necessarily unique, this may have unexpected behavior.</p>
<p>If you're having trouble figuring out the name of a window that you want to manipulate, look at the Selenium log messageswhich identify the names of windows created via window.open (and therefore intercepted by Selenium). You will see messageslike the following for each window as it is opened:</p>
<p>&quot;debug: window.open call intercepted; window ID (which you can use with selectWindow()) is &quot;myNewWindow&quot;&quot;</p>
<p>In some cases, Selenium will be unable to intercept a call to window.open (if the call occurs during or before the &quot;onLoad&quot; event, for example).(This is bug SEL-339.) In those cases, you can force Selenium to notice the open window's name by using the Selenium openWindow command, usingan empty (blank) url, like this: openWindow(&quot;&quot;, &quot;myFunnyWindow&quot;).</p>
<dl> 
<dt>$window_id is the JavaScript window ID of the window to select</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;select_pop_up($window_id)</dt> 
<dd>Simplifies the process of selecting a popup window (and does not offerfunctionality beyond what &quot;selectWindow()&quot; already provides).</dd>
</dl> <ul> <li>If &quot;windowID&quot; is either not specified, or specified as&quot;null&quot;, the first non-top window is selected. The top window is the onethat would be selected by &quot;selectWindow()&quot; without providing a&quot;windowID&quot; . This should not be used when more than one popupwindow is in play.</li> <li>Otherwise, the window will be looked up considering&quot;windowID&quot; as the following in order: 1) the &quot;name&quot; of thewindow, as specified to &quot;window.open()&quot;; 2) a javascriptvariable which is a reference to a window; and 3) the title of thewindow. This is the same ordered lookup performed by&quot;selectWindow&quot; .</li>
</ul> <dl> 
<dt>$window_id is an identifier for the popup window, which can take on a number of different meanings</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>deselect_pop_up()</b></dt> 
<dd>Selects the main window. Functionally equivalent to using&quot;selectWindow()&quot; and specifying no value for&quot;windowID&quot;.</dd> 
<dt>$sel-&gt;select_frame($locator)</dt> 
<dd>Selects a frame within the current window. (You may invoke this commandmultiple times to select nested frames.) To select the parent frame, use&quot;relative=parent&quot; as a locator; to select the top frame, use &quot;relative=top&quot;.You can also select a frame by its 0-based index number; select the first frame with&quot;index=0&quot;, or the third frame with &quot;index=2&quot;. You may also use a DOM expression to identify the frame you want directly,like this: &quot;dom=frames[&quot;main&quot;].frames[&quot;subframe&quot;]&quot;</dd>
</dl> <dl> 
<dt>$locator is an element locator identifying a frame or iframe</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_whether_this_frame_match_frame_expression($current_frame_string, $target)</dt> 
<dd>Determine whether current/locator identify the frame containing this running code. This is useful in proxy injection mode, where this code runs in everybrowser frame and window, and sometimes the selenium server needs to identifythe &quot;current&quot; frame. In this case, when the test calls selectFrame, thisroutine is called for each frame to figure out which one has been selected.The selected frame will return true, while all others will return false.</dd>
</dl> <dl> 
<dt>$current_frame_string is starting frame</dt> 
 
<dt>$target is new frame (which might be relative to the current one)</dt> 

</dl> <dl> 
<dt>Returns true if the new frame is this code's window</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_whether_this_window_match_window_expression($current_window_string, $target)</dt> 
<dd>Determine whether currentWindowString plus target identify the window containing this running code. This is useful in proxy injection mode, where this code runs in everybrowser frame and window, and sometimes the selenium server needs to identifythe &quot;current&quot; window. In this case, when the test calls selectWindow, thisroutine is called for each window to figure out which one has been selected.The selected window will return true, while all others will return false.</dd>
</dl> <dl> 
<dt>$current_window_string is starting window</dt> 
 
<dt>$target is new window (which might be relative to the current one, e.g., &quot;_parent&quot;)</dt> 

</dl> <dl> 
<dt>Returns true if the new window is this code's window</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;wait_for_pop_up($window_id, $timeout)</dt> 
<dd>Waits for a popup window to appear and load up.</dd>
</dl> <dl> 
<dt>$window_id is the JavaScript window &quot;name&quot; of the window that will appear (not the text of the title bar) If unspecified, or specified as &quot;null&quot;, this command will wait for the first non-top window to appear (don't rely on this if you are working with multiple popups simultaneously).</dt> 
 
<dt>$timeout is a timeout in milliseconds, after which the action will return with an error. If this value is not specified, the default Selenium timeout will be used. See the <b>setTimeout()</b> command.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>choose_cancel_on_next_confirmation()</b></dt> 
<dd>By default, Selenium's overridden window.<b>confirm()</b> function willreturn true, as if the user had manually clicked OK; after runningthis command, the next call to <b>confirm()</b> will return false, as ifthe user had clicked Cancel. Selenium will then resume using thedefault behavior for future confirmations, automatically returning true (OK) unless/until you explicitly call this command for eachconfirmation. <p>Take note - every time a confirmation comes up, you mustconsume it with a corresponding getConfirmation, or elsethe next selenium operation will fail.</p> </dd> 
<dt>$sel-&gt;<b>choose_ok_on_next_confirmation()</b></dt> 
<dd>Undo the effect of calling chooseCancelOnNextConfirmation. Notethat Selenium's overridden window.<b>confirm()</b> function will normally automaticallyreturn true, as if the user had manually clicked OK, so you shouldn'tneed to use this command unless for some reason you need to changeyour mind prior to the next confirmation. After any confirmation, Selenium will resume using thedefault behavior for future confirmations, automatically returning true (OK) unless/until you explicitly call chooseCancelOnNextConfirmation for eachconfirmation. <p>Take note - every time a confirmation comes up, you mustconsume it with a corresponding getConfirmation, or elsethe next selenium operation will fail.</p> </dd> 
<dt>$sel-&gt;answer_on_next_prompt($answer)</dt> 
<dd>Instructs Selenium to return the specified answer string in response tothe next JavaScript prompt [window.<b>prompt()</b>].</dd>
</dl> <dl> 
<dt>$answer is the answer to give in response to the prompt pop-up</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>go_back()</b></dt> 
<dd>Simulates the user clicking the &quot;back&quot; button on their browser.</dd> 
<dt>$sel-&gt;<b>refresh()</b></dt> 
<dd>Simulates the user clicking the &quot;Refresh&quot; button on their browser.</dd> 
<dt>$sel-&gt;<b>close()</b></dt> 
<dd>Simulates the user clicking the &quot;close&quot; button in the titlebar of a popupwindow or tab.</dd> 
<dt>$sel-&gt;<b>is_alert_present()</b></dt> 
<dd>Has an alert occurred? This function never throws an exception</dd>
</dl> <dl> 
<dt>Returns true if there is an alert</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>is_prompt_present()</b></dt> 
<dd>Has a prompt occurred? This function never throws an exception</dd>
</dl> <dl> 
<dt>Returns true if there is a pending prompt</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>is_confirmation_present()</b></dt> 
<dd>Has <b>confirm()</b> been called? This function never throws an exception</dd>
</dl> <dl> 
<dt>Returns true if there is a pending confirmation</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_alert()</b></dt> 
<dd>Retrieves the message of a JavaScript alert generated during the previous action, or fail if there were no alerts. Getting an alert has the same effect as manually clicking OK. If analert is generated but you do not consume it with getAlert, the next Selenium actionwill fail. <p>Under Selenium, JavaScript alerts will NOT pop up a visible alertdialog.</p> <p>Selenium does NOT support JavaScript alerts that are generated in apage's <b>onload()</b> event handler. In this case a visible dialog WILL begenerated and Selenium will hang until someone manually clicks OK.</p> </dd>
</dl> <dl> 
<dt>Returns The message of the most recent JavaScript alert</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_confirmation()</b></dt> 
<dd>Retrieves the message of a JavaScript confirmation dialog generated duringthe previous action. By default, the confirm function will return true, having the same effectas manually clicking OK. This can be changed by prior execution of thechooseCancelOnNextConfirmation command. <p>If an confirmation is generated but you do not consume it with getConfirmation,the next Selenium action will fail.</p> <p>NOTE: under Selenium, JavaScript confirmations will NOT pop up a visibledialog.</p> <p>NOTE: Selenium does NOT support JavaScript confirmations that aregenerated in a page's <b>onload()</b> event handler. In this case a visibledialog WILL be generated and Selenium will hang until you manually clickOK.</p> </dd>
</dl> <dl> 
<dt>Returns the message of the most recent JavaScript confirmation dialog</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_prompt()</b></dt> 
<dd>Retrieves the message of a JavaScript question prompt dialog generated duringthe previous action. Successful handling of the prompt requires prior execution of theanswerOnNextPrompt command. If a prompt is generated but youdo not get/verify it, the next Selenium action will fail. <p>NOTE: under Selenium, JavaScript prompts will NOT pop up a visibledialog.</p> <p>NOTE: Selenium does NOT support JavaScript prompts that are generated in apage's <b>onload()</b> event handler. In this case a visible dialog WILL begenerated and Selenium will hang until someone manually clicks OK.</p> </dd>
</dl> <dl> 
<dt>Returns the message of the most recent JavaScript question prompt</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_location()</b></dt> 
<dd>Gets the absolute URL of the current page.</dd>
</dl> <dl> 
<dt>Returns the absolute URL of the current page</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_title()</b></dt> 
<dd>Gets the title of the current page.</dd>
</dl> <dl> 
<dt>Returns the title of the current page</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_body_text()</b></dt> 
<dd>Gets the entire text of the page.</dd>
</dl> <dl> 
<dt>Returns the entire text of the page</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_value($locator)</dt> 
<dd>Gets the (whitespace-trimmed) value of an input field (or anything else with a value parameter).For checkbox/radio elements, the value will be &quot;on&quot; or &quot;off&quot; depending onwhether the element is checked or not.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> <dl> 
<dt>Returns the element value, or &quot;on/off&quot; for checkbox/radio elements</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_text($locator)</dt> 
<dd>Gets the text of an element. This works for any element that containstext. This command uses either the textContent (Mozilla-like browsers) orthe innerText (IE-like browsers) of the element, which is the renderedtext shown to the user.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> <dl> 
<dt>Returns the text of the element</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;highlight($locator)</dt> 
<dd>Briefly changes the backgroundColor of the specified element yellow. Useful for debugging.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_eval($script)</dt> 
<dd>Gets the result of evaluating the specified JavaScript snippet. The snippet mayhave multiple lines, but only the result of the last line will be returned. Note that, by default, the snippet will run in the context of the &quot;selenium&quot;object itself, so &quot;this&quot; will refer to the Selenium object. Use &quot;window&quot; torefer to the window of your application, e.g. &quot;window.document.getElementById('foo')&quot; <p>If you need to usea locator to refer to a single element in your application page, you canuse &quot;this.browserbot.findElement(&quot;id=foo&quot;)&quot; where &quot;id=foo&quot; is your locator.</p> </dd>
</dl> <dl> 
<dt>$script is the JavaScript snippet to run</dt> 

</dl> <dl> 
<dt>Returns the results of evaluating the snippet</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;is_checked($locator)</dt> 
<dd>Gets whether a toggle-button (checkbox/radio) is checked. Fails if the specified element doesn't exist or isn't a toggle-button.</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to a checkbox or radio button</dt> 

</dl> <dl> 
<dt>Returns true if the checkbox is checked, false otherwise</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_table($table_cell_address)</dt> 
<dd>Gets the text from a cell of a table. The cellAddress syntaxtableLocator.row.column, where row and column start at 0.</dd>
</dl> <dl> 
<dt>$table_cell_address is a cell address, e.g. &quot;foo.1.4&quot;</dt> 

</dl> <dl> 
<dt>Returns the text from the specified cell</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_selected_labels($select_locator)</dt> 
<dd>Gets all option labels (visible text) for selected options in the specified select or multi-select element.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns an array of all selected option labels in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_selected_label($select_locator)</dt> 
<dd>Gets option label (visible text) for selected option in the specified select element.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns the selected option label in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_selected_values($select_locator)</dt> 
<dd>Gets all option values (value attributes) for selected options in the specified select or multi-select element.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns an array of all selected option values in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_selected_value($select_locator)</dt> 
<dd>Gets option value (value attribute) for selected option in the specified select element.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns the selected option value in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_selected_indexes($select_locator)</dt> 
<dd>Gets all option indexes (option number, starting at 0) for selected options in the specified select or multi-select element.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns an array of all selected option indexes in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_selected_index($select_locator)</dt> 
<dd>Gets option index (option number, starting at 0) for selected option in the specified select element.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns the selected option index in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_selected_ids($select_locator)</dt> 
<dd>Gets all option element IDs for selected options in the specified select or multi-select element.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns an array of all selected option IDs in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_selected_id($select_locator)</dt> 
<dd>Gets option element ID for selected option in the specified select element.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns the selected option ID in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;is_something_selected($select_locator)</dt> 
<dd>Determines whether some option in a drop-down menu is selected.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns true if some option has been selected, false otherwise</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_select_options($select_locator)</dt> 
<dd>Gets all option labels in the specified select drop-down.</dd>
</dl> <dl> 
<dt>$select_locator is an element locator identifying a drop-down menu</dt> 

</dl> <dl> 
<dt>Returns an array of all option labels in the specified select drop-down</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_attribute($attribute_locator)</dt> 
<dd>Gets the value of an element attribute. The value of the attribute maydiffer across browsers (this is the case for the &quot;style&quot; attribute, forexample).</dd>
</dl> <dl> 
<dt>$attribute_locator is an element locator followed by an @ sign and then the name of the attribute, e.g. &quot;foo@bar&quot;</dt> 

</dl> <dl> 
<dt>Returns the value of the specified attribute</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;is_text_present($pattern)</dt> 
<dd>Verifies that the specified text pattern appears somewhere on the rendered page shown to the user.</dd>
</dl> <dl> 
<dt>$pattern is a pattern to match with the text of the page</dt> 

</dl> <dl> 
<dt>Returns true if the pattern matches the text, false otherwise</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;is_element_present($locator)</dt> 
<dd>Verifies that the specified element is somewhere on the page.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> <dl> 
<dt>Returns true if the element is present, false otherwise</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;is_visible($locator)</dt> 
<dd>Determines if the specified element is visible. Anelement can be rendered invisible by setting the CSS &quot;visibility&quot;property to &quot;hidden&quot;, or the &quot;display&quot; property to &quot;none&quot;, either for theelement itself or one if its ancestors. This method will fail ifthe element is not present.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> <dl> 
<dt>Returns true if the specified element is visible, false otherwise</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;is_editable($locator)</dt> 
<dd>Determines whether the specified input element is editable, ie hasn't been disabled.This method will fail if the specified element isn't an input element.</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 

</dl> <dl> 
<dt>Returns true if the input element is editable, false otherwise</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_all_buttons()</b></dt> 
<dd>Returns the IDs of all buttons on the page. If a given button has no ID, it will appear as &quot;&quot; in this array.</dd>
</dl> <dl> 
<dt>Returns the IDs of all buttons on the page</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_all_links()</b></dt> 
<dd>Returns the IDs of all links on the page. If a given link has no ID, it will appear as &quot;&quot; in this array.</dd>
</dl> <dl> 
<dt>Returns the IDs of all links on the page</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_all_fields()</b></dt> 
<dd>Returns the IDs of all input fields on the page. If a given field has no ID, it will appear as &quot;&quot; in this array.</dd>
</dl> <dl> 
<dt>Returns the IDs of all field on the page</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_attribute_from_all_windows($attribute_name)</dt> 
<dd>Returns an array of JavaScript property values from all known windows having one.</dd>
</dl> <dl> 
<dt>$attribute_name is name of an attribute on the windows</dt> 

</dl> <dl> 
<dt>Returns the set of values of this attribute from all known windows.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;dragdrop($locator, $movements_string)</dt> 
<dd>deprecated - use dragAndDrop instead</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$movements_string is offset in pixels from the current location to which the element should be moved, e.g., &quot;+70,-300&quot;</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;set_mouse_speed($pixels)</dt> 
<dd>Configure the number of pixels between &quot;mousemove&quot; events during dragAndDrop commands (default=10). Setting this value to 0 means that we'll send a &quot;mousemove&quot; event to every single pixelin between the start location and the end location; that can be very slow, and maycause some browsers to force the JavaScript to timeout. <p>If the mouse speed is greater than the distance between the two dragged objects, we'lljust send one &quot;mousemove&quot; at the start location and then one final one at the end location.</p> </dd>
</dl> <dl> 
<dt>$pixels is the number of pixels between &quot;mousemove&quot; events</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_mouse_speed()</b></dt> 
<dd>Returns the number of pixels between &quot;mousemove&quot; events during dragAndDrop commands (default=10).</dd>
</dl> <dl> 
<dt>Returns the number of pixels between &quot;mousemove&quot; events during dragAndDrop commands (default=10)</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;drag_and_drop($locator, $movements_string)</dt> 
<dd>Drags an element a certain distance and then drops it</dd>
</dl> <dl> 
<dt>$locator is an element locator</dt> 
 
<dt>$movements_string is offset in pixels from the current location to which the element should be moved, e.g., &quot;+70,-300&quot;</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;drag_and_drop_to_object($locator_of_object_to_be_dragged, $locator_of_drag_destination_object)</dt> 
<dd>Drags an element and drops it on another element</dd>
</dl> <dl> 
<dt>$locator_of_object_to_be_dragged is an element to be dragged</dt> 
 
<dt>$locator_of_drag_destination_object is an element whose location (i.e., whose center-most pixel) will be the point where locatorOfObjectToBeDragged is dropped</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>window_focus()</b></dt> 
<dd>Gives focus to the currently selected window</dd> 
<dt>$sel-&gt;<b>window_maximize()</b></dt> 
<dd>Resize currently selected window to take up the entire screen</dd> 
<dt>$sel-&gt;<b>get_all_window_ids()</b></dt> 
<dd>Returns the IDs of all windows that the browser knows about in an array.</dd>
</dl> <dl> 
<dt>Returns Array of identifiers of all windows that the browser knows about.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_all_window_names()</b></dt> 
<dd>Returns the names of all windows that the browser knows about in an array.</dd>
</dl> <dl> 
<dt>Returns Array of names of all windows that the browser knows about.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_all_window_titles()</b></dt> 
<dd>Returns the titles of all windows that the browser knows about in an array.</dd>
</dl> <dl> 
<dt>Returns Array of titles of all windows that the browser knows about.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_html_source()</b></dt> 
<dd>Returns the entire HTML source between the opening andclosing &quot;html&quot; tags.</dd>
</dl> <dl> 
<dt>Returns the entire HTML source</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;set_cursor_position($locator, $position)</dt> 
<dd>Moves the text cursor to the specified position in the given input element or textarea.This method will fail if the specified element isn't an input element or textarea.</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to an input element or textarea</dt> 
 
<dt>$position is the numerical position of the cursor in the field; position should be 0 to move the position to the beginning of the field. You can also set the cursor to -1 to move it to the end of the field.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_element_index($locator)</dt> 
<dd>Get the relative index of an element to its parent (starting from 0). The comment node and empty text nodewill be ignored.</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to an element</dt> 

</dl> <dl> 
<dt>Returns of relative index of the element to its parent (starting from 0)</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;is_ordered($locator1, $locator2)</dt> 
<dd>Check if these two elements have same parent and are ordered siblings in the DOM. Two same elements willnot be considered ordered.</dd>
</dl> <dl> 
<dt>$locator1 is an element locator pointing to the first element</dt> 
 
<dt>$locator2 is an element locator pointing to the second element</dt> 

</dl> <dl> 
<dt>Returns true if element1 is the previous sibling of element2, false otherwise</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_element_position_left($locator)</dt> 
<dd>Retrieves the horizontal position of an element</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to an element OR an element itself</dt> 

</dl> <dl> 
<dt>Returns of pixels from the edge of the frame.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_element_position_top($locator)</dt> 
<dd>Retrieves the vertical position of an element</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to an element OR an element itself</dt> 

</dl> <dl> 
<dt>Returns of pixels from the edge of the frame.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_element_width($locator)</dt> 
<dd>Retrieves the width of an element</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to an element</dt> 

</dl> <dl> 
<dt>Returns width of an element in pixels</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_element_height($locator)</dt> 
<dd>Retrieves the height of an element</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to an element</dt> 

</dl> <dl> 
<dt>Returns height of an element in pixels</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_cursor_position($locator)</dt> 
<dd>Retrieves the text cursor position in the given input element or textarea; beware, this may not work perfectly on all browsers. Specifically, if the cursor/selection has been cleared by JavaScript, this command will tend toreturn the position of the last location of the cursor, even though the cursor is now gone from the page. This is filed as http://jira.openqa.org/browse/SEL-243 (SEL-243). This method will fail if the specified element isn't an input element or textarea, or there is no cursor in the element.</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to an input element or textarea</dt> 

</dl> <dl> 
<dt>Returns the numerical position of the cursor in the field</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_expression($expression)</dt> 
<dd>Returns the specified expression. This is useful because of JavaScript preprocessing.It is used to generate commands like assertExpression and waitForExpression.</dd>
</dl> <dl> 
<dt>$expression is the value to return</dt> 

</dl> <dl> 
<dt>Returns the value passed in</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_xpath_count($xpath)</dt> 
<dd>Returns the number of nodes that match the specified xpath, eg. &quot;//table&quot; would givethe number of tables.</dd>
</dl> <dl> 
<dt>$xpath is the xpath expression to evaluate. do NOT wrap this expression in a '<b>count()</b>' function; we will do that for you.</dt> 

</dl> <dl> 
<dt>Returns the number of nodes that match the specified xpath</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;assign_id($locator, $identifier)</dt> 
<dd>Temporarily sets the &quot;id&quot; attribute of the specified element, so you can locate it in the futureusing its ID rather than a slow/complicated XPath. This ID will disappear once the page isreloaded.</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to an element</dt> 
 
<dt>$identifier is a string to be used as the ID of the specified element</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;allow_native_xpath($allow)</dt> 
<dd>Specifies whether Selenium should use the native in-browser implementationof XPath (if any native version is available); if you pass &quot;false&quot; tothis function, we will always use our pure-JavaScript xpath library.Using the pure-JS xpath library can improve the consistency of xpathelement locators between different browser vendors, but the pure-JSversion is much slower than the native implementations.</dd>
</dl> <dl> 
<dt>$allow is boolean, true means we'll prefer to use native XPath; false means we'll only use JS XPath</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;ignore_attributes_without_value($ignore)</dt> 
<dd>Specifies whether Selenium will ignore xpath attributes that have novalue, i.e. are the empty string, when using the non-native xpathevaluation engine. You'd want to do this for performance reasons in IE.However, this could break certain xpaths, for example an xpath that looksfor an attribute whose value is NOT the empty string.The hope is that such xpaths are relatively rare, but the user shouldhave the option of using them. Note that this only influences xpathevaluation when using the ajaxslt engine (i.e. not &quot;javascript-xpath&quot;).</dd>
</dl> <dl> 
<dt>$ignore is boolean, true means we'll ignore attributes without value at the expense of xpath &quot;correctness&quot;; false means we'll sacrifice speed for correctness.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;wait_for_condition($script, $timeout)</dt> 
<dd>Runs the specified JavaScript snippet repeatedly until it evaluates to &quot;true&quot;.The snippet may have multiple lines, but only the result of the last linewill be considered. Note that, by default, the snippet will be run in the runner's test window, not in the windowof your application. To get the window of your application, you can usethe JavaScript snippet &quot;selenium.browserbot.getCurrentWindow()&quot;, and thenrun your JavaScript in there</dd>
</dl> <dl> 
<dt>$script is the JavaScript snippet to run</dt> 
 
<dt>$timeout is a timeout in milliseconds, after which this command will return with an error</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;set_timeout($timeout)</dt> 
<dd>Specifies the amount of time that Selenium will wait for actions to complete. Actions that require waiting include &quot;open&quot; and the &quot;waitFor*&quot; actions. The default timeout is 30 seconds.</dd>
</dl> <dl> 
<dt>$timeout is a timeout in milliseconds, after which the action will return with an error</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;wait_for_page_to_load($timeout)</dt> 
<dd>Waits for a new page to load. You can use this command instead of the &quot;AndWait&quot; suffixes, &quot;clickAndWait&quot;, &quot;selectAndWait&quot;, &quot;typeAndWait&quot; etc.(which are only available in the JS API). <p>Selenium constantly keeps track of new pages loading, and sets a &quot;newPageLoaded&quot;flag when it first notices a page load. Running any other Selenium command afterturns the flag to false. Hence, if you want to wait for a page to load, you mustwait immediately after a Selenium command that caused a page-load.</p> </dd>
</dl> <dl> 
<dt>$timeout is a timeout in milliseconds, after which this command will return with an error</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;wait_for_frame_to_load($frame_address, $timeout)</dt> 
<dd>Waits for a new frame to load. Selenium constantly keeps track of new pages and frames loading, and sets a &quot;newPageLoaded&quot; flag when it first notices a page load. See waitForPageToLoad for more information.</dd>
</dl> <dl> 
<dt>$frame_address is FrameAddress from the server side</dt> 
 
<dt>$timeout is a timeout in milliseconds, after which this command will return with an error</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>get_cookie()</b></dt> 
<dd>Return all cookies of the current page under test.</dd>
</dl> <dl> 
<dt>Returns all cookies of the current page under test</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;get_cookie_by_name($name)</dt> 
<dd>Returns the value of the cookie with the specified name, or throws an error if the cookie is not present.</dd>
</dl> <dl> 
<dt>$name is the name of the cookie</dt> 

</dl> <dl> 
<dt>Returns the value of the cookie</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;is_cookie_present($name)</dt> 
<dd>Returns true if a cookie with the specified name is present, or false otherwise.</dd>
</dl> <dl> 
<dt>$name is the name of the cookie</dt> 

</dl> <dl> 
<dt>Returns true if a cookie with the specified name is present, or false otherwise.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;create_cookie($name_value_pair, $options_string)</dt> 
<dd>Create a new cookie whose path and domain are same with those of current pageunder test, unless you specified a path for this cookie explicitly.</dd>
</dl> <dl> 
<dt>$name_value_pair is name and value of the cookie in a format &quot;name=value&quot;</dt> 
 
<dt>$options_string is options for the cookie. Currently supported options include 'path', 'max_age' and 'domain'. the optionsString's format is &quot;path=/path/, max_age=60, domain=.foo.com&quot;. The order of options are irrelevant, the unit of the value of 'max_age' is second. Note that specifying a domain that isn't a subset of the current domain will usually fail.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;delete_cookie($name, $options_string)</dt> 
<dd>Delete a named cookie with specified path and domain. Be careful; to delete a cookie, youneed to delete it using the exact same path and domain that were used to create the cookie.If the path is wrong, or the domain is wrong, the cookie simply won't be deleted. Alsonote that specifying a domain that isn't a subset of the current domain will usually fail.Since there's no way to discover at runtime the original path and domain of a given cookie,we've added an option called 'recurse' to try all sub-domains of the current domain withall paths that are a subset of the current path. Beware; this option can be slow. Inbig-O notation, it operates in O(n*m) time, where n is the number of dots in the domainname and m is the number of slashes in the path.</dd>
</dl> <dl> 
<dt>$name is the name of the cookie to be deleted</dt> 
 
<dt>$options_string is options for the cookie. Currently supported options include 'path', 'domain' and 'recurse.' The optionsString's format is &quot;path=/path/, domain=.foo.com, recurse=true&quot;. The order of options are irrelevant. Note that specifying a domain that isn't a subset of the current domain will usually fail.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>delete_all_visible_cookies()</b></dt> 
<dd>Calls deleteCookie with recurse=true on all cookies visible to the current page.As noted on the documentation for deleteCookie, recurse=true can be much slowerthan simply deleting the cookies using a known domain/path.</dd> 
<dt>$sel-&gt;set_browser_log_level($log_level)</dt> 
<dd>Sets the threshold for browser-side logging messages; log messages beneath this threshold will be discarded.Valid logLevel strings are: &quot;debug&quot;, &quot;info&quot;, &quot;warn&quot;, &quot;error&quot; or &quot;off&quot;.To see the browser logs, you need toeither show the log window in GUI mode, or enable browser-side logging in Selenium RC.</dd>
</dl> <dl> 
<dt>$log_level is one of the following: &quot;debug&quot;, &quot;info&quot;, &quot;warn&quot;, &quot;error&quot; or &quot;off&quot;</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;run_script($script)</dt> 
<dd>Creates a new &quot;script&quot; tag in the body of the current test window, and adds the specified text into the body of the command. Scripts run inthis way can often be debugged more easily than scripts executed usingSelenium's &quot;getEval&quot; command. Beware that JS exceptions thrown in these scripttags aren't managed by Selenium, so you should probably wrap your scriptin try/catch blocks if there is any chance that the script will throwan exception.</dd>
</dl> <dl> 
<dt>$script is the JavaScript snippet to run</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;add_location_strategy($strategy_name)</dt> 
<dd>Defines a new function for Selenium to locate elements on the page.For example,if you define the strategy &quot;foo&quot;, and someone runs click(&quot;foo=blah&quot;), we'llrun your function, passing you the string &quot;blah&quot;, and click on the element that your functionreturns, or throw an &quot;Element not found&quot; error if your function returns null.We'll pass three arguments to your function:</dd>
</dl> <ul> <li>locator: the string the user passed in</li> <li>inWindow: the currently selected window</li> <li>inDocument: the currently selected document</li>
</ul> <p>The function must return null if the element can't be found.</p>
<dl> 
<dt>$strategy_name is the name of the strategy to define; this should use only letters [a-zA-Z] with no spaces or other punctuation.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;capture_entire_page_screenshot($filename, $kwargs)</dt> 
<dd>Saves the entire contents of the current window canvas to a PNG file.Contrast this with the captureScreenshot command, which captures thecontents of the OS viewport (i.e. whatever is currently being displayedon the monitor), and is implemented in the RC only. Currently this onlyworks in Firefox when running in chrome mode, and in IE non-HTA usingthe EXPERIMENTAL &quot;Snapsie&quot; utility. The Firefox implementation is mostlyborrowed from the Screengrab! Firefox extension. Please seehttp://www.screengrab.org and http://snapsie.sourceforge.net/ fordetails.</dd>
</dl> <dl> 
<dt>$filename is the path to the file to persist the screenshot as. No filename extension will be appended by default. Directories will not be created if they do not exist, and an exception will be thrown, possibly by native code.</dt> 
 
<dt>$kwargs is a kwargs string that modifies the way the screenshot is captured. Example: &quot;background=#CCFFDD&quot;. Currently valid options:</dt> 

</dl> <dl> 
<dt>background the background CSS for the HTML document. This may be useful to set for capturing screenshots of less-than-ideal layouts, for example where absolute positioning causes the calculation of the canvas dimension to fail and a black background is exposed (possibly obscuring black text).</dt> 

</dl>  
<dl> 
<dt>$sel-&gt;rollup($rollup_name, $kwargs)</dt> 
<dd>Executes a command rollup, which is a series of commands with a uniquename, and optionally arguments that control the generation of the set ofcommands. If any one of the rolled-up commands fails, the rollup isconsidered to have failed. Rollups may also contain nested rollups.</dd>
</dl> <dl> 
<dt>$rollup_name is the name of the rollup command</dt> 
 
<dt>$kwargs is keyword arguments string that influences how the rollup expands into commands</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;add_script($script_content, $script_tag_id)</dt> 
<dd>Loads script content into a new script tag in the Selenium document. Thisdiffers from the runScript command in that runScript adds the script tagto the document of the AUT, not the Selenium document. The followingentities in the script content are replaced by the characters they represent: &amp;lt; &amp;gt; &amp;amp;The corresponding remove command is removeScript.</dd>
</dl> <dl> 
<dt>$script_content is the Javascript content of the script to add</dt> 
 
<dt>$script_tag_id is (optional) the id of the new script tag. If specified, and an element with this id already exists, this operation will fail.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;remove_script($script_tag_id)</dt> 
<dd>Removes a script tag from the Selenium document identified by the givenid. Does nothing if the referenced tag doesn't exist.</dd>
</dl> <dl> 
<dt>$script_tag_id is the id of the script element to remove.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;use_xpath_library($library_name)</dt> 
<dd>Allows choice of one of the available libraries.</dd>
</dl> <dl> 
<dt>$library_name is name of the desired library Only the following three can be chosen:</dt> 

</dl> <ul> <li>&quot;ajaxslt&quot; - Google's library</li> <li>&quot;javascript-xpath&quot; - Cybozu Labs' faster library</li> <li>&quot;default&quot; - The default library. Currently the default library is &quot;ajaxslt&quot; .</li>
</ul> 
<pre> If libraryName isn't one of these three, then  no change will be made.
</pre> 
<dl> 
<dt>$sel-&gt;set_context($context)</dt> 
<dd>Writes a message to the status bar and adds a note to the browser-sidelog.</dd>
</dl> <dl> 
<dt>$context is the message to be sent to the browser</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;attach_file($field_locator, $file_locator)</dt> 
<dd>Sets a file input (upload) field to the file listed in fileLocator</dd>
</dl> <dl> 
<dt>$field_locator is an element locator</dt> 
 
<dt>$file_locator is a URL pointing to the specified file. Before the file can be set in the input field (fieldLocator), Selenium RC may need to transfer the file to the local machine before attaching the file in a web page form. This is common in selenium grid configurations where the RC server driving the browser is not the same machine that started the test. Supported Browsers: Firefox (&quot;*chrome&quot;) only.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;capture_screenshot($filename)</dt> 
<dd>Captures a PNG screenshot to the specified file.</dd>
</dl> <dl> 
<dt>$filename is the absolute path to the file to be written, e.g. &quot;c:\blah\screenshot.png&quot;</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>capture_screenshot_to_string()</b></dt> 
<dd>Capture a PNG screenshot. It then returns the file as a base 64 encoded string.</dd>
</dl> <dl> 
<dt>Returns The base 64 encoded string of the screen shot (PNG file)</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;capture_entire_page_screenshot_to_string($kwargs)</dt> 
<dd>Downloads a screenshot of the browser current window canvas to a based 64 encoded PNG file. The <i>entire</i> windows canvas is captured,including parts rendered outside of the current view port.Currently this only works in Mozilla and when running in chrome mode.</dd>
</dl> <dl> 
<dt>$kwargs is A kwargs string that modifies the way the screenshot is captured. Example: &quot;background=#CCFFDD&quot;. This may be useful to set for capturing screenshots of less-than-ideal layouts, for example where absolute positioning causes the calculation of the canvas dimension to fail and a black background is exposed (possibly obscuring black text).</dt> 

</dl> <dl> 
<dt>Returns The base 64 encoded string of the page screenshot (PNG file)</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;<b>shut_down_selenium_server()</b></dt> 
<dd>Kills the running Selenium Server and all browser sessions. After you run this command, you will no longer be able to sendcommands to the server; you can't remotely start the server once it has been stopped. Normallyyou should prefer to run the &quot;stop&quot; command, which terminates the current browser session, rather than shutting down the entire server.</dd> 
<dt>$sel-&gt;<b>retrieve_last_remote_control_logs()</b></dt> 
<dd>Retrieve the last messages logged on a specific remote control. Useful for error reports, especiallywhen running multiple remote controls in a distributed environment. The maximum number of log messagesthat can be retrieve is configured on remote control startup.</dd>
</dl> <dl> 
<dt>Returns The last N log messages as a multi-line string.</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;key_down_native($keycode)</dt> 
<dd>Simulates a user pressing a key (without releasing it yet) by sending a native operating system keystroke.This function uses the java.awt.Robot class to send a keystroke; this more accurately simulates typinga key on the keyboard. It does not honor settings from the shiftKeyDown, controlKeyDown, altKeyDown andmetaKeyDown commands, and does not target any particular HTML element. To send a keystroke to a particularelement, focus on the element first before running this command.</dd>
</dl> <dl> 
<dt>$keycode is an integer keycode number corresponding to a java.awt.event.KeyEvent; note that Java keycodes are NOT the same thing as JavaScript keycodes!</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;key_up_native($keycode)</dt> 
<dd>Simulates a user releasing a key by sending a native operating system keystroke.This function uses the java.awt.Robot class to send a keystroke; this more accurately simulates typinga key on the keyboard. It does not honor settings from the shiftKeyDown, controlKeyDown, altKeyDown andmetaKeyDown commands, and does not target any particular HTML element. To send a keystroke to a particularelement, focus on the element first before running this command.</dd>
</dl> <dl> 
<dt>$keycode is an integer keycode number corresponding to a java.awt.event.KeyEvent; note that Java keycodes are NOT the same thing as JavaScript keycodes!</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;key_press_native($keycode)</dt> 
<dd>Simulates a user pressing and releasing a key by sending a native operating system keystroke.This function uses the java.awt.Robot class to send a keystroke; this more accurately simulates typinga key on the keyboard. It does not honor settings from the shiftKeyDown, controlKeyDown, altKeyDown andmetaKeyDown commands, and does not target any particular HTML element. To send a keystroke to a particularelement, focus on the element first before running this command.</dd>
</dl> <dl> 
<dt>$keycode is an integer keycode number corresponding to a java.awt.event.KeyEvent; note that Java keycodes are NOT the same thing as JavaScript keycodes!</dt> 

</dl> 
<dl> 
<dt>$sel-&gt;wait_for_text_present($text, $timeout)</dt> 
<dd>Waits until $text is present in the html source</dd> 
<dt>$sel-&gt;wait_for_element_present($locator, $timeout)</dt> 
<dd>Waits until $locator is present</dd> 
<dt>$sel-&gt;is_location($expected_location)</dt> 
<dd>Verify the location of the current page ends with the expected location. If an URL querystring is provided, this is checked as well.</dd>
</dl> <dl> 
<dt>$expected_location is the location to match.</dt> 

</dl> <p>Note: This function is deprecated, use <b>get_location()</b> instead.</p> <dl> 
<dt>$sel-&gt;get_checked($locator)</dt> 
<dd>Gets whether a toggle-button (checkbox/radio) is checked. Fails if the specified element doesn't exist or isn't a toggle-button.</dd>
</dl> <dl> 
<dt>$locator is an element locator pointing to a checkbox or radio button.</dt> 

</dl> <p>Note: This function is deprecated, use <b>is_checked()</b> instead.</p> <dl> 
<dt>$sel-&gt;is_selected($locator, $option_locator)</dt> 
<dd>Verifies that the selected option of a drop-down satisfies the optionSpecifier. <p>See the select command for more information about option locators.</p> </dd>
</dl> <dl> 
<dt>$locator is an element locator.</dt> 
 
<dt>$option_locator is an option locator, typically just an option label (e.g. &quot;John Smith&quot;).</dt> 

</dl> <p>Note: This function is deprecated, use the get_selected_*() methods instead.</p> <dl> 
<dt>$sel-&gt;get_selected_options($locator)</dt> 
<dd>Gets all option labels for selected options in the specified select or multi-select element.</dd>
</dl> <dl> 
<dt>$locator is an element locator.</dt> 

</dl> <p>Note: This function is deprecated, use <b>get_selected_labels()</b> instead.</p> <dl> 
<dt>$sel-&gt;<b>get_absolute_location()</b></dt> 
<dd>Gets the absolute URL of the current page. <p>Note: This function is deprecated, use <b>get_location()</b> instead.</p> </dd>
</dl> <h2>NAME</h2>
<p>WWW::Selenium - Perl Client for the Selenium Remote Control test tool</p> <h2>SEE ALSO</h2>
<p>For more information about Selenium Remote Control, visit the website at &lt;http://www.openqa.org/selenium-rc/&gt;.</p>
<p>Selenium Remote Control maintained by Dan Fabulich &lt;dfabulich@warpmail.net&gt;</p> <h2>BUGS</h2>
<p>The Selenium Remote Control JIRA issue tracking system is available online at &lt;http://jira.openqa.org/browse/SRC&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Maintained by: Matt Phillips &lt;mattp@cpan.org&gt;, Luke Closs &lt;lukec@cpan.org&gt;</li> <li>Originally by Mattia Barbon &lt;mbarbon@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2006 by ThoughtWorks, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
