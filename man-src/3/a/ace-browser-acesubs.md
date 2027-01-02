---
title: "Ace::Browser::AceSubs(3)"
name: "ace-browser-acesubs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-browser-acesubs/"
description: "Ace::Browser::AceSubs – Subroutines for AceBrowser"
---

<p>Ace::Browser::AceSubs – Subroutines for AceBrowser</p> <h2>SYNOPSIS</h2>
<pre><code>  use Ace;
  use Ace::Browser::AceSubs;
  use CGI qw(:standard);
  use CGI::Cookie;
  my $obj = GetAceObject() || AceNotFound();
  PrintTop($obj);
  print $obj-&gt;asHTML;
  PrintBottom();</code></pre><h2>DESCRIPTION</h2>
<p>Ace::Browser::AceSubs exports a set of routines that are useful for creating search pages and displays for AceBrowser CGI pages. See http://stein.cshl.org/AcePerl/AceBrowser.</p>
<p>The following subroutines are exported by default:</p>

<pre>  AceError
  AceMissing
  AceNotFound
  Configuration
  DoRedirect
  GetAceObject
  Object2URL
  ObjectLink
  OpenDatabase
  PrintTop
  PrintBottom
  Url
</pre>
<p>The following subroutines are exported if explicitly requested:</p>

<pre>  AceAddCookie
  AceInit
  AceHeader
  AceMultipleChoices
  AceRedirect
  DB_Name
  Footer
  Header
  ResolveUrl
  Style
  Toggle
  TypeSelector
</pre>
<p>To load the default subroutines load the module with:</p>

<pre>   use Ace::Browser::AceSubs;
</pre>
<p>To bring in a set of optionally routines, load the module with:</p>

<pre>   use Ace::Browser::AceSubs qw(AceInit AceRedirect);
</pre>
<p>To bring in all the default subroutines, plus some of the optional ones:</p>

<pre>   use Ace::Browser::AceSubs qw(:DEFAULT AceInit AceRedirect);
</pre>
<p>There are two main types of AceBrowser scripts:</p>
<dl> 
<dt>display scripts</dt> 
<dd>These are called with the CGI parameters b&lt;name&gt; and b&lt;class&gt;, corresponding to the name and class of an AceDB object to display. The subroutine <b>GetAceObject()</b> will return the requested object, or undef if the object does not exist. <p>To retrieve the parameters, use the CGI.pm <b>param()</b> method:</p>  <pre>  $name  = param('name');
  $class = param('class');
    </pre> </dd> 
<dt>search scripts</dt> 
<dd>These are not called with any CGI parameters on their first invocation, but can define their own parameter lists by creating fill-out forms. The AceBrowser system remembers the last search performed by a search script in a cookie and regenerates the CGI parameters the next time the user selects that search script.</dd>
</dl> <h2>SUBROUTINES</h2>
<p>The following sections describe the exported subroutines.</p>
<dl> 
<dt>AceError($message)</dt> 
<dd>This subroutine will print out an error message and exit the script. The text of the message is taken from $message.</dd> 
<dt><b>AceHeader()</b></dt> 
<dd>This function prints the HTTP header and issues a number of cookies used for maintaining AceBrowser state. It is not exported by default.</dd> 
<dt>AceAddCookie(@cookies)</dt> 
<dd>This subroutine, which must be called b&lt;after&gt; <b>OpenDatabase()</b> and/or <b>GetAceObject()</b> and b&lt;before&gt; <b>PrintTop()</b>, will add one or more cookies to the outgoing HTTP headers that are emitted by <b>AceHeader()</b>. Cookies must be CGI::Cookie objects.</dd> 
<dt><b>AceInit()</b></dt> 
<dd>This subroutine initializes the AcePerl connection to the configured database. If the database cannot be opened, it generates an error message and exits. This subroutine is not exported by default, but is called by <b>PrintTop()</b> and <b>Header()</b> internally.</dd> 
<dt>AceMissing([$class,$name])</dt> 
<dd>This subroutine will print out an error message indicating that an object is present in AceDB, but that the information the user requested is absent. It will then exit the script. This is infrequently encountered when following XREFed objects. If the class and name of the object are not provided as arguments, they are taken from CGI's <b>param()</b> function.</dd> 
<dt>AceMultipleChoices($symbol,$report,$objects)</dt> 
<dd>This function is called when a search has recovered multiple objects and the user must make a choice among them. The user is presented with an ordered list of the objects, and asked to click on one of them. <p>The three arguments are:</p>  <pre>   $symbol   The keyword or query string the user was searching
             on, undef if none.
   $report   The symbolic name of the current display, or undef
             if none.
   $objects  An array reference containing the Ace objects in
             question.
    </pre> <p>This subroutine is not exported by default.</p> </dd> 
<dt>AceNotFound([$class,$name])</dt> 
<dd>This subroutine will print out an error message indicating that the requested object is not present in AceDB, even as a name. It will then exit the script. If the class and name of the object are not provided as arguments, they are taken from CGI's <b>param()</b> function.</dd> 
<dt>($uri,$physical_path) = AcePicRoot($directory)</dt> 
<dd>This function returns the physical and URL paths of a temporary directory in which the pic script can write pictures. Not exported by default. Returns a two-element list containing the URL and physical path.</dd> 
<dt>AceRedirect($report,$object)</dt> 
<dd>This function redirects the user to a named display script for viewing an Ace object. It is used, for example, to convert a request for a sequence into a request for a protein:  <pre>  $obj = GetAceObject();
  if ($obj-&gt;CDS) {
    my $protein = $obj-&gt;Corresponding_protein;
    AceRedirect('protein',$protein);
  }
    </pre> <p>AceRedirect must be called b&lt;before&gt; <b>PrintTop()</b> or <b>AceHeader()</b>. It invokes <b>exit()</b>, so it will not return.</p> <p>This subroutine is not exported by default. It differs from <b>DoRedirect()</b> in that it displays a message to the user for two seconds before it generates the new page. It also allows the display to be set explicitly, rather than determined automatically by the AceBrowser system.</p> </dd> 
<dt>$configuration = <b>Configuration()</b></dt> 
<dd>The <b>Configuration()</b> function returns the Ace::Browser::SiteDefs object for the current session. From this object you can retrieve information from the configuration file.</dd> 
<dt>$name = <b>DB_Name()</b></dt> 
<dd>This function returns the symbolic name of the current database, for example &quot;default&quot;.</dd> 
<dt>DoRedirect($object)</dt> 
<dd>This subroutine immediately redirects to the default display for the Ace::Object indicated by $object and exits the script. It must be called before <b>PrintTop()</b> or any other HTML-generating code. It differs from <b>AceRedirect()</b> in that it generates a fast redirect without alerting the user. <p>This function is not exported by default.</p> </dd> 
<dt>$footer = <b>Footer()</b></dt> 
<dd>This function returns the contents of the footer as a string, but does not print it out. It is not exported by default.</dd> 
<dt>$object = <b>GetAceObject()</b></dt> 
<dd>This function is called by display scripts to return the Ace::Object.that the user wishes to view. It automatically opens or refreshes the database, and performs the request using the values of the &quot;name&quot; and &quot;class&quot; CGI variables. <p>If a single object is found, the function returns it as the function result. If no objects are found, it returns undef. If more than one object is found, the function invokes <b>AceMultipleChoices()</b> and exits the script.</p> </dd> 
<dt>$html = <b>Header()</b></dt> 
<dd>This subroutine returns the boilerplate at the top of the HTML page as a string, but does not print it out. It is not exported by default.</dd> 
<dt>$url = Object2URL($object)</dt> 
 
<dt>$url = Object2URL($name,$class)</dt> 
<dd>In its single-argument form, this function takes an AceDB Object and returns an AceBrowser URL. The URL chosen is determined by the configuration settings. <p>It is also possible to pass Object2URL an object name and class, in the case that an AceDB object isn't available.</p> <p>The return value is a URL.</p> </dd> 
<dt>$link = ObjectLink($object [,$link_text])</dt> 
<dd>This function converts an AceDB object into a hypertext link. The first argument is an Ace::Object. The second, optional argument is the text to use for the link. If not provided, the object's name becomes the link text. <p>This function is used extensively to create cross references between Ace::Objects on AceBrowser pages.</p> <p>Example:</p>  <pre>  my $author = $db-&gt;fetch(Author =&gt; 'Sulston JE');
  print ObjectLink($author,$author-&gt;Full_name);
    </pre> <p>This will print out a link to a page that will display details on the author page. The text of the link will be the value of the Full_name tag.</p> </dd> 
<dt>$db = <b>OpenDatabase()</b></dt> 
<dd>This function opens the Acedb database designated by the configuration file. In modperl environments, this function caches database handles and reuses them, pinging and reopening them in the case of timeouts. <p>This function is not exported by default.</p> </dd> 
<dt>PrintTop($object,$class,$title,@html_headers)</dt> 
<dd>The <b>PrintTop()</b> function generates all the boilerplate at the top of a typical AceBrowser page, including the HTTP header information, the page title, the navigation bar for searches, the web site banner, the type selector for choosing alternative displays, and a level-one header. <p>Call it with one or more arguments. The arguments are:</p>  <pre>  $object    An AceDB object.  The navigation bar and title will be
             customized for the object.
  $class     If no AceDB object is available, then you can pass 
             a string containing the AceDB class that this page is
             designed to display.
  $title     A title to use for the HTML page and the first level-one
             header.  If not provided, a generic title &quot;Report for
             Object&quot; is generated.
  @html_headers  Additional HTML headers to pass to the the CGI.pm
             start_html.
    </pre> </dd> 
<dt><b>PrintBottom()</b></dt> 
<dd>The <b>PrintBottom()</b> function outputs all the boilerplate at the bottom of a typical AceBrowser page. If a user-defined footer is present in the configuration file, that is printed. Otherwise, the method prints a horizontal rule followed by links to the site home page, the AcePerl home page, the privacy policy, and the feedback page.</dd> 
<dt>$hashref = <b>Style()</b></dt> 
<dd>This subroutine returns a hashref containing a reference to the configured stylesheet, in the following format:  <pre>  { -src =&gt; '/ace/stylesheets/current_stylesheet.css' }
    </pre> <p>This hash is suitable for passing to the -style argument of CGI.pm's <b>start_html()</b> function, or for use as an additional header in <b>PrintTop()</b>. You may add locally-defined stylesheet elements to the hash before calling <b>start_html()</b>. See the pic script for an example of how this is done this.</p> <p>This function is not exported by default.</p> </dd> 
<dt>$url = ResolveUrl($url,$param)</dt> 
<dd>Given a URL and a set of parameters, this function does the necessary magic to add the symbolic database name to the end of the URL (if needed) and then tack the parameters onto the end. <p>A typical call is:</p>  <pre>  $url = ResolveUrl('/cgi-bin/ace/generic/tree','name=fred;class=Author');
    </pre> <p>This function is not exported by default.</p> </dd> 
<dt>$boolean = Toggle($section,[$label,$object_count,$add_plural,$add_count])</dt> 
 
<dt>($link,$bool) = Toggle($section,$label,$object_count,$add_plural,$add_count)</dt> 
<dd>The <b>Toggle()</b> subroutine makes it easy to create HTML sections that open and close when the user selects a toggle icon (a yellow triangle). <p><b>Toggle()</b> can be used to manage multiple collapsible HTML sections, but each section must have a unique name. The required first argument is the section name. Optional arguments are:</p>  <pre>  $label         The text of the generated link, for example &quot;sequence&quot;
  $object_count  The number of objects that opening the section will reveal
  $add_plural    If true, the label will be pluralized when
                 appropriate
  $add_count     If true, the label will have the object count added
                 when appropriate
    </pre> <p>In a scalar context, <b>Toggle()</b> prints the link HTML and returns a boolean flag. A true result indicates that the section is expanded and should be generated. A false result indicates that the section is collapsed.</p> <p>In a list context, <b>Toggle()</b> returns a two-element list. The first element is the HTML link that expands and contracts the section. The second element is a boolean that indicates whether the section is currently open or closed.</p> <p>This example indicates typical usage:</p>  <pre>  my $sequence = GetAceObject();
  print &quot;sequence name = &quot;,$sequence,&quot;\n&quot;;
  print &quot;sequence clone = &quot;,$sequence-&gt;Clone,&quot;\n&quot;;
  if (Toggle('dna','Sequence DNA')) {
      print $sequence-&gt;asDNA;
  }
    </pre> <p>An alternative way to do the same thing:</p>  <pre>  my $sequence = GetAceObject();
  print &quot;sequence name = &quot;,$sequence,&quot;\n&quot;;
  print &quot;sequence clone = &quot;,$sequence-&gt;Clone,&quot;\n&quot;;
  my ($link,$open) = Toggle('dna','Sequence DNA');
  print $link;
  print $sequence-&gt;asDNA if $open;
    </pre> </dd> 
<dt>$html = TypeSelector($name,$class)</dt> 
<dd>This subroutine generates the HTML for the type selector navigation bar. The links in the bar are dynamically generated based on the values of $name and $class. This function is called by <b>PrintTop()</b>. It is not exported by default.</dd> 
<dt>$url = Url($display,$params)</dt> 
<dd>Given a symbolic display name, such as &quot;tree&quot; and a set of parameters, this function looks up its URL and then calls <b>ResolveUrl()</b> to create a single Url. <p>When hard-coding relative URLs into AceBrowser scripts, it is important to pass them through <b>Url()</b>. The reason for this is that AceBrowser may need to attach the database name to the URL in order to identify it.</p> <p>Example:</p>  <pre>  my $url = Url('../sequence_dump',&quot;name=$name;long_dump=yes&quot;);
  print a({-href=&gt;$url},'Dump this sequence');
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Object, Ace::Browser::SiteDefs, Ace::Browsr::SearchSubs, the README.ACEBROWSER file.</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
