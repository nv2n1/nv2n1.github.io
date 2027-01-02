---
title: "Weasel::Session(3)"
name: "weasel-session"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weasel-session/"
description: "Weasel::Session – Connection to an encapsulated test driver"
---

<p>Weasel::Session – Connection to an encapsulated test driver</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>  use Weasel;
  use Weasel::Session;
  use Weasel::Driver::Selenium2;
  my $weasel = Weasel-&gt;new(
       default_session =&gt; 'default',
       sessions =&gt; {
          default =&gt; Weasel::Session-&gt;new(
            driver =&gt; Weasel::Driver::Selenium2-&gt;new(%opts),
          ),
       });
  $weasel-&gt;session-&gt;get('http://localhost/index');</code></pre><h2>DESCRIPTION</h2>
<p>The session represents a connection to a browser window, allowing interaction with that window. It abstracts from the protocol being used for such access; meaning that the true interactions may be achieved through Selenium, W3C Web Driver, Cypress, Playwright or any other protocol or access method as long as the driver adheres to the Weasel::DriverRole protocol of the required minimum version.</p>  <h2>ATTRIBUTES</h2>
<dl> 
<dt>driver</dt> 
<dd>Holds a reference to the sessions's driver.</dd> 
<dt>widget_groups</dt> 
<dd>Contains the list of widget groups to be used with the session, or uses all groups when undefined. <p>Note: this functionality allows one to load multiple groups into the running perl instance, while using different groups in various sessions.</p> </dd> 
<dt>base_url</dt> 
<dd>Holds the prefix that will be prepended to every URL passed to this API. The prefix can be an environment variable, e.g. ${VARIABLE}. It will be expanded and default to hppt://localhost:5000 if not defined. If it is not an environment variable, it will be used as is.</dd> 
<dt>page</dt> 
<dd>Holds the root element of the target HTML page (the 'html' tag).</dd> 
<dt>log_hook</dt> 
<dd>Upon instantiation can be set to log consumer; a function of 3 arguments: <br/> 1. the name of the event <br/> 2. the text to be logged (or a coderef to be called without arguments returning such)</dd> 
<dt>page_class</dt> 
<dd>Upon instantiation can be set to an alternative class name for the &quot;page&quot; attribute.</dd> 
<dt>retry_timeout</dt> 
<dd>The number of seconds to poll for a condition to become true. Global setting for the &quot;wait_for&quot; function.</dd> 
<dt>poll_delay</dt> 
<dd>The number of seconds to wait between state polling attempts. Global setting for the &quot;wait_for&quot; function.</dd> 
<dt>state</dt> 
<dd>Holds one of</dd>
</dl> <ul> <li>initial</li> <li>started</li> <li>stopped</li>
</ul> <p>Before the first page is loaded into the browser, the value of the &quot;state&quot; property is &quot;initial&quot;. After the first &quot;get&quot; call, the value changes to &quot;started&quot;.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>clear($element)</dt> 
<dd>Clears any input entered into elements supporting it. Generally applies to textarea elements and input elements of type text and password.</dd> 
<dt>click([$element])</dt> 
<dd>Simulates a single mouse click. If an element argument is provided, that element is clicked. Otherwise, the browser window is clicked at the current mouse location.</dd> 
<dt>find($element, $locator [, scheme =&gt; $scheme] [, widget_args =&gt; \@args ] [, %locator_args])</dt> 
<dd>Finds the first child of $element matching $locator. <p>See Weasel::Element's &quot;find&quot; function for more documentation.</p> </dd> 
<dt>find_all($element, $locator, [, scheme =&gt; $scheme] [, widget_args =&gt; \@args ] [, %locator_args ])</dt> 
<dd>Finds all child elements of $element matching $locator. Returns, depending on scalar or list context, an arrayref or a list with matching elements. <p>See Weasel::Element's &quot;find_all&quot; function for more documentation.</p> </dd> 
<dt>get($url)</dt> 
<dd>Loads $url into the active browser window of the driver connection, after prefixing with &quot;base_url&quot;.</dd> 
<dt>get_attribute($element, $attribute)</dt> 
<dd>Returns the value of the attribute named by $attribute of the element identified by $element, or &quot;undef&quot; if the attribute isn't defined.</dd> 
<dt>get_text($element)</dt> 
<dd>Returns the 'innerHTML' of the element identified by $element.</dd> 
<dt>set_attribute($element_id, $attribute_name, $value)</dt> 
<dd>DEPRECATED <p>Changes the value of the attribute named by $attribute_name to $value for the element identified by $element_id.</p> </dd> 
<dt>get_selected($element_id)</dt> 
<dd>DEPRECATED <p>Please use &quot;$self-&quot;get_attribute('selected')&gt; instead.</p> </dd> 
<dt>set_selected($element_id, $value)</dt> 
<dd>DEPRECATED <p>Please use &quot;$self-&quot;set_attribute('selected', $value)&gt; instead.</p> </dd> 
<dt>is_displayed($element)</dt> 
<dd>Returns a boolean value indicating if the element identified by $element is visible on the page, i.e. that it can be scrolled into the viewport for interaction.</dd> 
<dt>screenshot($fh)</dt> 
<dd>Writes a screenshot of the browser's window to the filehandle $fh. <p>Note: this version assumes pictures of type PNG will be written; <br/> later versions may provide a means to query the exact image type of <br/> screenshots being generated.</p> </dd> 
<dt>start</dt> 
<dd>Starts a new or stopped session. <p>Sets &quot;state&quot; back to the value &quot;initial&quot;.</p> </dd> 
<dt>restart</dt> 
<dd>Restarts a session by resetting it and starting. <p>Sets &quot;state&quot; back to the value &quot;initial&quot;.</p> </dd> 
<dt>stop</dt> 
 
<dt>started</dt> 
<dd>Returns a &quot;true&quot; value when the session has been started.</dd> 
<dt>get_page_source($fh)</dt> 
<dd>Writes a get_page_source of the browser's window to the filehandle $fh.</dd> 
<dt>send_keys($element, @keys)</dt> 
<dd>Send the characters specified in the strings in @keys to $element, simulating keyboard input.</dd> 
<dt>tag_name($element)</dt> 
<dd>Returns the tag name of the element identified by $element.</dd> 
<dt>wait_for($callback, [ retry_timeout =&gt; $number,] [poll_delay =&gt; $number,] [ on_timeout =&gt; \&amp;cb ])</dt> 
<dd>Polls $callback-&gt;() until it returns true, or &quot;wait_timeout&quot; expires -- whichever comes first. <p>The arguments retry_timeout and poll_delay can be used to override the session-global settings.</p> </dd> 
<dt>_logged($wrapped_fn, $event, $log_item, $log_item_pre)</dt> 
<dd>Invokes &quot;log_hook&quot; when it's defined, before and after calling $wrapped_fn with no arguments, with the 'pre_' and 'post_' prefixes to the event name. <p>$log_item can be a fixed string or a function of one argument returning the string to be logged. The argument passed into the function is the value returned by the $wrapped_fn.</p> <p>In case there is no $log_item_pre to be called on the 'pre_' event, $log_item will be used instead, with no arguments.</p> <p>For performance reasons, the $log_item and $log_item_pre - when coderefs - aren't called; instead they are passed as-is to the $log_hook for lazy evaluation.</p> </dd> 
<dt>_wrap_widget($_id)</dt> 
<dd>Finds all matching widget selectors to wrap the driver element in. <p>In case of multiple matches, selects the most specific match (the one with the highest number of requirements).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Weasel</p> <h2>AUTHOR</h2>
<p>Erik Huelsmann</p> <h2>CONTRIBUTORS</h2>
<pre> Erik Huelsmann
 Yves Lavoie
</pre> <h2>MAINTAINERS</h2>
<p>Erik Huelsmann</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Bugs can be filed in the GitHub issue tracker for the Weasel project: <br/> https://github.com/perl-weasel/weasel/issues</p> <h2>SOURCE</h2>
<p>The source code repository for Weasel is at <br/> https://github.com/perl-weasel/weasel</p> <h2>SUPPORT</h2>
<p>Community support is available through perl-weasel@googlegroups.com &lt;mailto:perl-weasel@googlegroups.com&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<pre> (C) 2016-2023  Erik Huelsmann
</pre>
<p>Licensed under the same terms as Perl.</p>
