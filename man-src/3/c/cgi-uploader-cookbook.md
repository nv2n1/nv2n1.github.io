---
title: "CGI::Uploader::Cookbook(3)"
name: "cgi-uploader-cookbook"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-uploader-cookbook/"
description: "CGI::Uploader::Cookbook – Examples of CGI::Uploader usage"
---

<p>CGI::Uploader::Cookbook – Examples of CGI::Uploader usage</p> <h2>Description</h2>
<p>&quot;CGI::Uploader::Cookbook&quot; is a tutorial that accompanies the <b>CGI::Uploader</b> distribution. It shows example syntax for common uses.</p>
<p>&quot;CGI::Uploader&quot; module is designed to help with the task of managing files uploaded through a CGI application. The files are stored on the file system, and the file attributes stored in a SQL database.</p> <h2>Introduction to CGI::Uploader</h2> <h3>A Little History</h3>
<p>The release of this module represents a culmination of seven years of experience managing file uploads as a professional website developer for Summersault, LLC (&lt;http://www.summersault.com/&gt;). Over that time I noticed patterns that were re-usable from project to project. I went through several versions and rewrites of modules that attempted to be 'generic' and not need modification when the next project came along. With CGI::Uploader, I believe I finally have a solution that I will continue to be happy with and I think others will be find generally useful. Enjoy!</p> <h3>Freedom of Choice</h3>
<p>I endeavored to make CGI::Uploader to work within a variety of system designs. It offers you freedom choice in the following areas:</p>
<ul> <li>Database Choice <p>MySQL and Postgres are supported directly. The SQL used is very simple-- support for additional databases should be trivial.</p> </li> <li>Choice of Query Provider <p>The query object used may provided by &quot;CGI.pm&quot;, &quot;CGI::Simple&quot; or &quot;Apache::Request&quot;. Another source could be used by overriding the &quot;upload&quot; method.</p> </li> <li>File Storage Schemes for Large and Small Projects <p>For small projects, all uploads can be stored in a single directory. For large projects, we provide the &quot;md5&quot; file scheme, which should scale well to millions of images, without burdening any single directory with storing too many of them.</p> </li> <li>Choice of Data Display <p>Because the meta data is stored in a straightforward SQL database table, you can retrieve your data and display in any number of custom ways. Several functions are also built in to help with common display tasks. The build_loc() method is used to construct the file system or URL path of an image, given it's ID and extension.</p> <p>fk_meta() provides an easy way to get the meta data of an upload by relating it to a foreign key in another table.</p> <p>Finally, transform_meta() is a basic function which transforms a hashref of data from the database into a format more useful for display, producing a hash that looks like this:</p>  <pre> {
     my_custom_prefix_id     =&gt; 523,
     my_custom_prefix_url    =&gt; 'http://localhost/images/uploads/523.pdf',
         my_custom_prefix_width  =&gt; 23,
         my_custom_prefix_height =&gt; 46,
 }
    </pre> </li> <li>Image Processor <p>While &quot;CGI::Uploader&quot; works with all types of file uploads, it contains a number of features to help with common tasks associated with image uploads.</p> <p>&quot;Image::Magick&quot; is the preferred image processing module for to use when creating the thumbnails. Support for &quot;GD&quot; is in progress. &quot;GD&quot; supports many fewer formats, but also has much fewer dependencies to get installed than &quot;Image::Magick&quot; does. Another providers could be used by extending or overriding the gen_thumb() method.</p> </li>
</ul> <h3>Just Three Essential Methods to Learn</h3>
<p>A goal of &lt;CGI::Uploader&gt; is to provide a high-level interface to make managing file uploads easy. Only three methods are needed to manage all the functions needed to store, update, delete and view the uploads attached to some database entity. Those methods are store_uploads(), delete_checked_uploads() and &quot;fk_meta&quot;.</p> <h3>More methods when you need them</h3>
<p>When your needs before more complex, you can call the lower-level functions in &quot;CGI::Uploader&quot; to meet your needs. Most functions use file names to access file uploads, so it's easy to use the module to manipulate files from other sources than the browser upload field.</p>
<p>For example, the gen_thumb() method is general purpose thumbnail creating routine.</p> <h2>Browse, Read, Edit, Add, Delete (BREAD) Example Application</h2>
<p>The following sections will provide a walk through of a simple application using CGI::Uploader. This is intended to provide the picture of how this module can be used. Some details have been glossed over. For a complete, working example application, please see the &quot;examples&quot; directory of the distribution.</p>
<p>Before &quot;CGI::Uploader&quot; can be useful, some setup needs to be done. You need some database tables to store the information in.</p> <h3>Example Database</h3>
<p>For these examples, we'll set up some tables to manage photos of friends. Here is the SQL to create such tables with Postgres:</p>

<pre>        -- Note the Postgres specific syntax here
    CREATE SEQUENCE upload_id_seq;
        CREATE TABLE uploads (
                upload_id   int primary key not null 
                                default nextval('upload_id_seq'),
                mime_type   character varying(64),
                extension   character varying(8), -- file extension
                width       integer,                 
                height      integer,
                gen_from_id integer
        );
 CREATE SEQUENCE friend_id_seq;
 CREATE TABLE address_book (
    friend_id       int primary key NOT NULL DEFAULT nextval('friend_id_seq'),
    full_name       varchar(64),
    -- these two reference uploads('upload_id'),
    photo_id            int,  
    photo_thumbnail_id  int 
 );
</pre>
<p>(<i>MySQL</i> is also supported. Check in the distribution for sample SQL 'Create' scripts for both <i>MySQL</i> and <i>Postgresql</i> databases).</p> <h3>Object Creation</h3>
<p>You can create one &quot;CGI::Uploader&quot; object and use it for adding, updating, viewing and deleting uploads. So don't despair that it has a few required parameters-- you only need to type them once! :)</p>

<pre> use CGI::Uploader::Transform::ImageMagick;
 my $u = CGI::Uploader-&gt;new(
        spec =&gt; {
                photo =&gt;  {
            gen_files =&gt; {
                photo_thumbnail =&gt; gen_thumb({ w =&gt; 100, h =&gt; 100}),
            }
        }
    }
        updir_url  =&gt; 'http://localhost/uploads',
        updir_path =&gt; '/home/friends/www/uploads',
        dbh            =&gt; $dbh, 
 );
</pre> <h2>Adding a Database Record and Related Uploads</h2>
<p>Before we can do anything else with the uploads, we need to get some added into the system.</p>
<p>&quot;CGI::Uploader&quot; is designed to make this happening easily as part of the normal process of adding a normal database record. In this case, we'll be adding a friend.</p> <h3>Example 'Add Form'</h3>
<p>Here's the form used to add a friend. It includes fields for the friend's name, and a photo of them.</p>

<pre> &lt;form action=&quot;your-script.cgi&quot; enctype=&quot;multipart/form-data&quot; METHOD=&quot;POST&quot;&gt;
    Friend Name: &lt;input type=&quot;text&quot; name=&quot;full_name&quot;&gt; &lt;br /&gt;
    Image: &lt;input type=&quot;file&quot; name=&quot;photo&quot;&gt;
    &lt;input type=&quot;submit&quot;&gt;
 &lt;/form&gt;
</pre>
<p>Notice that the 'enctype' is important for file uploads to work.</p>
<p>Notice we have a text field for a 'full_name' and a file upload field named 'photo'.</p> <h3>Processing the Add Form</h3>
<p>AS a first step for processing the 'add form', I recommend validating the form with Data::FormValidator. It includes several routines just to validate file uploads. However, it's not necessary to validate the form.</p>

<pre> # CGI::Simple provides a CGI.pm-like interface with much better performance 
 use CGI::Simple;
 my $q = CGI::Simple-&gt;new();
 my $form = $q-&gt;Vars; 
 my $friend = $u-&gt;store_uploads($form);
 # Now the $friend hash been transformed so it can easily inserted
 # It now looks like this:
 # {
 #    full_name =&gt; 'M. Lewis',
 #    photo_id =&gt; 3,
 #    photo_thumbnail_id =&gt; 4,
 # }
 # I like to use SQL::Interp for easy inserts.
 # See DBIx::Simple for an even more friendly wrapper.
 use SQL::Interp 'sql_interp';
 $dbh-&gt;do(sql_interp &quot;INSERT INTO address_book&quot;,$friend);
</pre> <h3>Database Result of Adding</h3>
<p>Here's what ended up in the database:</p>

<pre> address_book table:
  
 friend_id | full_name | photo_id | photo_thumbnail_id 
 -----------------------------------------------------
 2         | M. Lewis  |        3 |                 4 
 uploads table:
 upload_id | mime_type | extension | width | height | gen_from_id
 --------------------------------------------------------------------
         3 | image/png |      .png |   200 |    400 |    
         4 | image/png |      .png |    50 |    100 |               3
</pre>
<p>The files are stored on the file system. '4.png' was generated on the server a thumbnail of 3.png.</p>

<pre> /home/friends/www/uploads/3.png
 /home/friends/www/uploads/4.png
</pre> <h2>Displaying &amp; Linking to Uploads</h2>
<p>You don't strictly need this module to display the uploaded image. You could construct your own database queries and URLs instead. However, the &quot;fk_meta&quot; method is provided to simplify things for you.</p>
<p>Continuing with the example above, we would use this code to generate the details we need to display and link to the photo and thumbnail:</p>

<pre> my $href = $u-&gt;fk_meta(
        table    =&gt; 'address_book',
        where    =&gt; { friend_id =&gt; 2 },
        prefixes =&gt; [qw/photo photo_thumbnail/],
        );
</pre>
<p>That will fetch the details of the photo and thumbnail associated with the friend who is an ID of &quot;2&quot;.</p>
<p>The resulting hashref will look something like this:</p>

<pre> {
        photo_id                =&gt; 3,
        photo_url               =&gt;'http://localhost/uploads/3.png?23',
        photo_width     =&gt; 200,
        photo_height    =&gt; 400', 
        photo_thumbnail_id              =&gt; 4,
        photo_thumbnail_url     =&gt;'http://localhost/uploads/4.png?23',
        photo_thumbnail_width   =&gt; 50,
        photo_thumbnail_height  =&gt; 200', 
 }
</pre>
<p>This hashref can often be passed directly to a templating system such as HTML::Template for display.</p>
<p>You may be wondering about the query strings on the URLS. These are random numbers to defeat browser image caching, which is very useful on &quot;edit&quot; forms. This behavior may change or become optional in a future release.</p> <h2>Displaying an Update Form</h2>
<p>So now we've added 'M. Lewis' to our friend database and displayed his photo on the web. M. Lewis turned out not to be happy about this. He reports that the photo used was not his 'good side' and has sent a 'better' photo to use.</p>
<p>So now we need to have a form to update the photo from.</p>
<p>The form to update the upload will be a lot like the 'add form'. Additionally, it's nice to display a link to current upload on the form. This can be done using &quot;fk_meta&quot;, as demonstrated above.</p>
<p>Our Update Form might look like this if we are using HTML::Template for display:</p>

<pre> &lt;form action=&quot;your-script.cgi&quot; enctype=&quot;multipart/form-data&quot; METHOD=&quot;POST&quot;&gt;
    &lt;P&gt;Friend Name: &lt;input type=&quot;text&quot; name=&quot;full_name&quot;&gt; &lt;/p&gt;
        &lt;P&gt;
        &lt;a href=&quot;&lt;tmpl_var photo_url&gt;&quot;&gt;Current Image&lt;/a&gt; &lt;br/&gt;
        &lt;input type=&quot;checkbox&quot; value=&quot;1&quot; name=&quot;photo_delete&quot;&gt; Delete Image?
        &lt;/P&gt;
        &lt;input type=&quot;hidden&quot; name=&quot;photo_id&quot; value=&quot;&lt;tmpl_var photo_id&gt;&quot;&gt;
    &lt;p&gt;Image: &lt;input type=&quot;file&quot; name=&quot;photo&quot;&gt;&lt;/p&gt;
    &lt;input type=&quot;submit&quot;&gt;
 &lt;/form&gt;
</pre> <h3>Processing an Update Form</h3>
<p>Processing an update form is the most complicated part of application. From this form it's possible to add, update and delete uploads</p>
<p>To process the update form, we'll first delete any uploads that the user has requested to remove. Next, add and update any other uploads as need.</p>

<pre> my $friend = $q-&gt;Vars; 
 my @fk_names = $u-&gt;delete_checked_uploads;
 map { $friend-&gt;{$_} = undef } @fk_names;
 delete $friend-&gt;{photo_delete};
 $friend = $u-&gt;store_uploads($friend);
</pre>
<p>Although the call to store_uploads() looks the same as it did for adding a record, it works a little different now. Notice we passed a photo_id through the form above. Because this is present, that record will be updated instead of creating a new one.</p> <h2>Recipe Idea: Put an existing directory of photos on line</h2>
<p>You have an existing directory full of JIGS that you want to put on-line as a photo gallery, with medium and small versions created of all the images. &quot;CGI::Uploader&quot; is versatile enough to help in this situation as well.</p>
<p>Your spec might look like this:</p>

<pre> large_jpeg  =&gt; [
    { name =&gt; 'medium', w =&gt; 500, },
    { name =&gt; 'small',  w =&gt; 250,  
  ],
</pre>
<p>From there, read in all the file names and store all the files, with the smaller versions being created automatically for you along the way.</p>

<pre> for my $jpeg (&lt;*.jpg&gt;) {
   my %entity_upload_extra = $self-&gt;store_upload(
        file_field    =&gt; 'large_jpeg',
        src_file      =&gt; $jpeg,
        uploaded_mt   =&gt; 'image/jpeg',
        file_name     =&gt; $jpeg,
    );
 }
</pre>
<p>Now you may want to display a page containing all of the smallest thumbnails. If these IDs had been stored in another table, we could use <b>fk_meta()</b> to get all of the small thumbnails.</p>
<p>In this case, it is still possible to get a reasonable result by selecting images based on their size.</p>
<p>[TODO: example code for this needs to be written. ]</p> <h2>Recipe Idea: Handling anonymous image uploads</h2>
<p>It is also possible with CGI::Uploader to have many &quot;anynonmous&quot; uploads associated with another entity in the database.</p>
<p>[ TODO: And the documentation for how to that still needs to be written. :) ]</p> <h2>See Also</h2>
<p>CGI::Uploader</p> <h2>Author</h2>
<pre>  Mark Stosberg  &lt;mark@summersault.com&gt;
</pre>
