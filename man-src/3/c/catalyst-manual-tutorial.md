---
title: "Catalyst::Manual::Tutorial(3)"
name: "catalyst-manual-tutorial"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial/"
description: "Catalyst::Manual::Tutorial – Catalyst Tutorial: Overview"
---

<p>Catalyst::Manual::Tutorial – Catalyst Tutorial: Overview</p> <h2>DESCRIPTION</h2>
<p>The Catalyst framework is a flexible and comprehensive environment for quickly building high-functionality web applications. This tutorial is designed to provide a rapid introduction to its basics and its most commonly used features while focusing on real-world best practices.</p>
<p>We suggest that you read this introduction on the web. Make sure you are reading the latest version of the tutorial by visiting Catalyst::Manual::Tutorial. Alternatively you can use CPAN modules like Pod::Webserver, Pod::POM::Web, Pod::Browser (Catalyst based), or CPAN::Mini::Webserver to read a local copy of the tutorial.</p>
<p>The tutorial is divided into the following sections:</p>
<p><b>NOTE: CLICK THESE LINKS TO JUMP TO CHAPTERS</b> (the index links above only navigate inside this page).</p>
<dl> 
<dt>1.</dt> 
<dd>Introduction</dd> 
<dt>2.</dt> 
<dd>Catalyst Basics</dd> 
<dt>3.</dt> 
<dd>More Catalyst Basics</dd> 
<dt>4.</dt> 
<dd>Basic CRUD</dd> 
<dt>5.</dt> 
<dd>Authentication</dd> 
<dt>6.</dt> 
<dd>Authorization</dd> 
<dt>7.</dt> 
<dd>Debugging</dd> 
<dt>8.</dt> 
<dd>Testing</dd> 
<dt>9.</dt> 
<dd>Advanced CRUD</dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl>
<p>Final code tarballs for each chapter of the tutorial are available at &lt;http://dev.catalystframework.org/repos/Catalyst/trunk/examples/Tutorial/&gt;.</p> <h2>Detailed Table of Contents</h2> <h3>Chapter 1: Intro</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<ul> <li>VERSIONS AND CONVENTIONS USED IN THIS TUTORIAL</li> <li>CATALYST INSTALLATION</li> <li>DATABASES</li> <li>WHERE TO GET WORKING CODE</li>
</ul> <h3>Chapter 2: Catalyst Basics</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<ul> <li>CREATE A CATALYST PROJECT</li> <li>HELLO WORLD</li>
</ul> <ul> <li>The Simplest Way</li> <li>Hello, World! Using a View and a Template</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>CREATE A SIMPLE CONTROLLER AND AN ACTION</dd>
</dl> <h3>Chapter 3: More Catalyst Basics</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<ul> <li>CREATE A NEW APPLICATION</li> <li>EDIT THE LIST OF CATALYST PLUGINS</li> <li>CREATE A CATALYST CONTROLLER</li> <li>CATALYST VIEWS</li>
</ul> <ul> <li>Create a Catalyst View</li> <li>Create a TT Template Page</li> <li>Test Run The Application</li>
</ul> 
<ul> <li>CREATE A SQLITE DATABASE</li> <li>DATABASE ACCESS WITH DBIx::Class</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Create a Dynamic DBIC Model</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>ENABLE THE MODEL IN THE CONTROLLER</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Test Run The Application</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>CREATE A WRAPPER FOR THE VIEW</dd>
</dl> <ul> <li>Configure TT.pm For The Wrapper</li> <li>Create the Wrapper Template File and Stylesheet</li> <li>Test Run The Application</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>A STATIC DATABASE MODEL WITH DBIx::Class</dd>
</dl> <ul> <li>Create Static DBIC Schema Files</li> <li>Updating the Generated DBIC Schema Files</li> <li>Run The Application</li>
</ul> 
<ul> <li>UPDATING THE VIEW</li> <li>RUNNING THE APPLICATION FROM THE COMMAND LINE</li> <li>OPTIONAL INFORMATION</li>
</ul> <ul> <li>Using RenderView for the Default View</li> <li>Using The Default Template Name</li> <li>Return To A Manually-Specified Template</li>
</ul>  <h3>Chapter 4: Basic CRUD</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<dl> 
<dt>•</dt> 
<dd>FORMLESS SUBMISSION</dd>
</dl> <ul> <li>Include a Create Action in the Books Controller</li> <li>Include a Template for the url_create Action:</li> <li>Try the url_create Feature</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>CONVERT TO A CHAINED ACTION</dd>
</dl> <ul> <li>Try the Chained Action</li> <li>Refactor to Use a &quot;Base&quot; Method to Start the Chains</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>MANUALLY BUILDING A CREATE FORM</dd>
</dl> <ul> <li>Add a Method to Display the Form</li> <li>Add a Template for the Form</li> <li>Add Method to Process Form Values and Update Database</li> <li>Test Out the Form</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>A SIMPLE DELETE FEATURE</dd>
</dl> <ul> <li>Include a Delete Link in the List</li> <li>Add a Common Method to Retrieve a Book for the Chain</li> <li>Add a Delete Action to the Controller</li> <li>Try the Delete Feature</li> <li>Fixing a Dangerous URL</li> <li>Try the Delete and Redirect Logic</li> <li>Using uri_for to Pass Query Parameters</li> <li>Try the Delete and Redirect With Query Param Logic</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>EXPLORING THE POWER OF DBIC</dd>
</dl> <ul> <li>Add Datetime Columns to Our Existing Books Table</li> <li>Update DBIC to Automatically Handle the Datetime Columns</li> <li>Create a ResultSet Class</li> <li>Chaining ResultSets</li> <li>Adding Methods to Result Classes</li>
</ul>  <h3>Chapter 5: Authentication</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<dl> 
<dt>•</dt> 
<dd>BASIC AUTHENTICATION</dd>
</dl> <ul> <li>Add Users and Roles to the Database</li> <li>Add User and Role Information to DBIC Schema</li> <li>Sanity-Check Reload of Development Server</li> <li>Include Authentication and Session Plugins</li> <li>Configure Authentication</li> <li>Add Login and Logout Controllers</li> <li>Add a Login Form TT Template Page</li> <li>Add Valid User Check</li> <li>Displaying Content Only to Authenticated Users</li> <li>Try Out Authentication</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>USING PASSWORD HASHES</dd>
</dl> <ul> <li>Get a SHA-1 Hash for the Password</li> <li>Switch to SHA-1 Password Hashes in the Database</li> <li>Enable SHA-1 Hash Passwords in Catalyst::Plugin::Authentication::Store::DBIC</li> <li>Try Out the Hashed Passwords</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>USING THE SESSION FOR FLASH</dd>
</dl> <ul> <li>Try Out Flash</li> <li>Switch To Flash-To-Stash</li>
</ul>  <h3>Chapter 6: Authorization</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<dl> 
<dt>•</dt> 
<dd>BASIC AUTHORIZATION</dd>
</dl> <ul> <li>Update Plugins to Include Support for Authorization</li> <li>Add Config Information for Authorization</li> <li>Add Role-Specific Logic to the ``Book List'' Template</li> <li>Limit Books::add to admin Users</li> <li>Try Out Authentication And Authorization</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>ENABLE MODEL-BASED AUTHORIZATION</dd>
</dl> <h3>Chapter 7: Debugging</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<ul> <li>LOG STATEMENTS</li> <li>RUNNING CATALYST UNDER THE PERL DEBUGGER</li> <li>DEBUGGING MODULES FROM CPAN</li> <li>TT DEBUGGING</li>
</ul> <h3>Chapter 8: Testing</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<ul> <li>RUNNING THE &quot;CANNED&quot; CATALYST TESTS</li> <li>RUNNING A SINGLE TEST</li> <li>ADDING YOUR OWN TEST SCRIPT</li> <li>SUPPORTING BOTH PRODUCTION AND TEST DATABASES</li>
</ul> <h3>Chapter 9: Advanced CRUD</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<dl> 
<dt>•</dt> 
<dd>ADVANCED CRUD OPTIONS</dd>
</dl> <h3>Chapter 10: Appendices</h3>
<p>Note: Click on the heading in the previous line to jump to the actual chapter. Below is a &quot;table of contents&quot; for this chapter.</p>
<dl> 
<dt>•</dt> 
<dd>APPENDIX 1: CUT AND PASTE FOR POD-BASED EXAMPLES</dd>
</dl> <ul> <li>&quot;Un-indenting&quot; with Vi/Vim</li> <li>&quot;Un-indenting&quot; with Emacs</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>APPENDIX 2: USING MYSQL AND POSTGRESQL</dd>
</dl> <ul> <li>MySQL</li> <li>PostgreSQL</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>APPENDIX 3: IMPROVED HASHING SCRIPT</dd>
</dl> <h2>THANKS</h2>
<p>This tutorial would not have been possible without the input of many different people in the Catalyst community. In particular, the primary author would like to thank:</p>
<ul> <li>Sebastian Riedel for founding the Catalyst project.</li> <li>The members of the Catalyst Core Team for their tireless efforts to advance the Catalyst project. Although all of the Core Team members have played a key role in this tutorial, it would have never been possible without the critical contributions of: Matt Trout, for his unfathomable knowledge of all things Perl and Catalyst (and his willingness to answer lots of my questions); Jesse Sheidlower, for his incredible skill with the written word and dedication to improving the Catalyst documentation; and Yuval Kogman, for his work on the Catalyst &quot;Auth &amp; Authz&quot; plugins (the original focus of the tutorial) and other key Catalyst modules.</li> <li>Other Catalyst documentation folks like Kieren Diment, Gavin Henry, and Jess Robinson (including their work on the original Catalyst tutorial).</li> <li>Kieren Diment for his oversight of Catalyst-related documentation.</li> <li>Everyone on #catalyst and #catalyst-dev.</li> <li>Louis Moore (who thanks Marcello Romani and Tom Lanyon) for the PostgreSQL content in the Appendix.</li> <li>People who have emailed me with corrections and suggestions on the tutorial. As of the most recent release, this include: Florian Ragwitz, Mauro Andreolini, Jim Howard, Giovanni Gigante, William Moreno, Bryan Roach, Ashley Berlin, David Kamholz, Kevin Old, Henning Sprang, Jeremy Jones, David Kurtz, Ingo Wichmann, Shlomi Fish, Murray Walker, Adam Witney and xenoterracide (Caleb Cushing). Thanks to Devin Austin for coming up with an initial version of a non-TTSite wrapper page. Also, a huge thank you to Kiffin Gish for all the hard work on the &quot;database depluralization&quot; effort and Rafael Kitover for the work on updating the tutorial to include foreign key support for SQLite. I'm sure I am missing some names here... apologies for that (please let me know if you name should be here).</li>
</ul> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2010, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
