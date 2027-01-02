---
title: "Weasel::DriverRole(3)"
name: "weasel-driverrole"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weasel-driverrole/"
description: "Weasel::DriverRole – API definition for driver wrappers"
---

<p>Weasel::DriverRole – API definition for driver wrappers</p> <h2>VERSION</h2>
<p>0.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose;
  use Weasel::DriverRole;
  with 'Weasel::DriverRole';
  ...  # (re)implement the functions in Weasel::DriverRole</code></pre><h2>DESCRIPTION</h2>
<p>This module defines the API for all Weasel drivers to be implemented.</p>
<p>By using this role in the driver implementation module, an abstract method is implemented <b>croak()</b>ing if it's called.</p>  <h2>ATTRIBUTES</h2>
<dl> 
<dt>started</dt> 
<dd>Every session is associated with a driver instance. The &quot;started&quot; attribute holds a boolean value indicating whether or not the driver is ready to receive driver commands. <p>The value managed by the &quot;start&quot; and &quot;stop&quot; methods.</p> </dd>
</dl> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>implements</dt> 
<dd>This method returns the version number of the API which it fully implements. <p>Weasel::Session may carp (warn) the user about mismatching API levels in case a driver is coded against an earlier version than $Weasel::DriverRole::VERSION.</p> </dd> 
<dt>start</dt> 
<dd>This method allows setup of the driver. It is invoked before any web driver methods as per the Web driver methods section below.</dd> 
<dt>stop</dt> 
<dd>This method allows tear-down of the driver. After tear-down, the &quot;start&quot; method may be called again, so the this function should leave the driver in a restartable state.</dd> 
<dt>restart</dt> 
<dd>This function stops (if started) and starts the driver.</dd>
</dl> <h3>Web driver methods</h3>
<p><i>Terms</i></p>
<dl> 
<dt>element_id / parent_id</dt> 
<dd>These are opaque values used by the driver to identify DOM elements. <p>Note: The driver should always accept an xpath locator as an id value <br/> as well as id values returned from earlier driver calls</p> </dd>
</dl>
<p><i>API</i></p>
<dl> 
<dt>find_all( $parent_id, $locator, $scheme )</dt> 
<dd>Returns the _id values for the elements to be instantiated, matching the $locator using &quot;scheme&quot;. <p>Depending on array or scalar context, the return value is a list or an arrayref.</p> <p>Note: there's no function to find a single element. That function is implemented on the &quot;Weasel::Session&quot; level.</p> </dd> 
<dt>get( $url )</dt> 
<dd>Loads the page at $url into the driver's browser (browser emulator). <p>The $url passed in has been expanded by &quot;Weasel::Session&quot;, prepending a registered prefix.</p> </dd> 
<dt>is_displayed($element_id)</dt> 
<dd>Returns a boolean value indicating whether the element indicated by $element_id is interactable (can be selected, clicked on, etc)</dd> 
<dt>wait_for( $callback, retry_timeout =&gt; $num, poll_delay =&gt; $num, on_timeout =&gt; \&amp;cb )</dt> 
<dd>The driver may interpret the 'poll_delay' in one of two ways: <br/> 1. The 'poll_delay' equals the number of seconds between the start of <br/> successive poll requests <br/> 2. The 'poll_delay' equals the number of seconds to wait between the end <br/> of one poll request and the start of the next <p><i>Since 0.03:</i> Unless an &quot;on_timeout&quot; callback is provided, will &quot;die&quot; when the timeout has exceeded. Otherwise, call the provided callback.</p> <p>Note: The user should catch inside the callback any exceptions that are <br/> thrown inside the callback, unless such exceptions are allowed to <br/> terminate further polling attempts. <br/> I.e. this function doesn't guard against early termination by <br/> catching exceptions.</p> </dd> 
<dt>clear($element_id)</dt> 
<dd>Clicks on an element if an element id is provided, or on the current mouse location otherwise.</dd> 
<dt>click( [ $element_id ] )</dt> 
<dd>Clicks on an element if an element id is provided, or on the current mouse location otherwise.</dd> 
<dt><b>dblclick()</b></dt> 
<dd>Double clicks on the current mouse location.</dd> 
<dt>get_attribute($element_id, $attribute_name)</dt> 
<dd>Returns the value of the attribute named by $attribute_name of the element indicated by $element_id.</dd> 
<dt>get_page_source($fh)</dt> 
<dd>Writes a get_page_source of the browser's window to the filehandle $fh.</dd> 
<dt>get_text($element_id)</dt> 
<dd>Returns the HTML content of the element identified by $element_id, the so-called 'innerHTML'.</dd> 
<dt>set_attribute($element_id, $attribute_name, $value)</dt> 
<dd>DEPRECATED <p>Changes the value of the attribute named by $attribute_name to $value for the element identified by $element_id.</p> </dd> 
<dt>get_selected($element_id)</dt> 
<dd>DEPRECATED <p>Please use &quot;$self-&quot;get_attribute('selected')&gt; instead.</p> </dd> 
<dt>set_selected($element_id, $value)</dt> 
<dd>DEPRECATED <p>Please use &quot;$self-&quot;set_attribute('selected', $value)&gt; instead.</p> </dd> 
<dt>screenshot($fh)</dt> 
<dd>Takes a screenshot and writes the image to the file handle $fh. <p>Note: In the current version of the driver, it's assumed the <br/> driver writes a PNG image. Later versions may add APIs to <br/> get/set the type of image generated.</p> </dd> 
<dt>send_keys($element_id, @keys)</dt> 
<dd>Simulates key input into the element identified by $element_id. <p>@keys is an array of (groups of) inputs; multiple multi-character strings may be listed. In such cases the input will be appended. E.g.</p>  <pre>  $driver-&gt;send_keys($element_id, &quot;hello&quot;, ' ', &quot;world&quot;);
    </pre> <p>is valid input to enter the text &quot;hello world&quot; into $element_id.</p> <p>Note: Special keys are encoded according to the WebDriver spec. <br/> In case a driver implementation needs differentt encoding of <br/> special keys, this function should recode from the values <br/> found in <b>WebDriver::KEYS()</b> to the desired code-set</p> </dd> 
<dt>tag_name($element_id)</dt> 
<dd>The name of the HTML tag identified by $element_id.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Weasel</p> <h2>AUTHOR</h2>
<p>Erik Huelsmann</p> <h2>CONTRIBUTORS</h2>
<p>Erik Huelsmann Yves Lavoie</p> <h2>MAINTAINERS</h2>
<p>Erik Huelsmann</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> https://github.com/perl-weasel/weasel/issues</p> <h3>Other remarks</h3>
<p>Please note that version 0.04 didn't have any functional changes; the version number increase served simply to split out the driver role into a separate dist.</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> https://github.com/perl-weasel/weasel</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<pre> (C) 2016-2019  Erik Huelsmann
</pre>
<p>Licensed under the same terms as Perl.</p>
