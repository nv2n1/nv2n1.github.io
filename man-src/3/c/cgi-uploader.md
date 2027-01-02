---
title: "CGI::Uploader(3)"
name: "cgi-uploader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-uploader/"
description: "CGI::Uploader – Manage CGI uploads using SQL database"
---

<p>CGI::Uploader – Manage CGI uploads using SQL database</p> <h2>Synopsis</h2>
<pre><code> use CGI::Uploader::Transform::ImageMagick 'gen_thumb';
 my $u = CGI::Uploader-&gt;new(
    spec       =&gt; {
        # Upload one image named from the form field 'img'
        # and create one thumbnail for it.
        img_1 =&gt; {
            gen_files =&gt; {
                'img_1_thmb_1' =&gt; gen_thumb({ w =&gt; 100, h =&gt; 100 }),
              }
        },
    },
    updir_url  =&gt; 'http://localhost/uploads',
    updir_path =&gt; '/home/user/www/uploads',
        temp_dir   =&gt; '/home/user/www/uploads',
    dbh        =&gt; $dbh,
    query      =&gt; $q, # defaults to CGI-&gt;new(),
 );
 # ... now do something with $u</code></pre><h2>Description</h2>
<p>This module is designed to help with the task of managing files uploaded through a CGI application. The files are stored on the file system, and the file attributes stored in a SQL database.</p> <h2>Introduction and Recipes</h2>
<p>The CGI::Uploader::Cookbook provides a slightly more in depth introduction and recipes for a basic BREAD web application. (Browse, Read, Edit, Add, Delete).</p> <h2>Constructor</h2> <h3><b>new()</b></h3>
<pre> my $u = CGI::Uploader-&gt;new(
    spec       =&gt; {
         # The first image has 2 different sized thumbnails
           img_1 =&gt; {
             gen_files =&gt; {
                     'img_1_thmb_1' =&gt; gen_thumb({ w =&gt; 100, h =&gt; 100 }),
                     'img_1_thmb_2' =&gt; gen_thumb({ w =&gt; 50, h =&gt; 50 }),
             }
           },
       },
        # Just upload it
        img_2 =&gt; {},
        # Downsize the large image to these maximum dimensions if it's larger
        img_3 =&gt; {
            # Besides generating dependent files
            # We can also transform the file itself
            # Here, we shrink the image to be wider than 380
            transform_method =&gt; \&amp;gen_thumb,
            # demostrating the old-style param passing
            params =&gt; [{ w =&gt; 380 }],
        }
    },
    updir_url  =&gt; 'http://localhost/uploads',
    updir_path =&gt; '/home/user/www/uploads',
    dbh        =&gt; $dbh,
    query      =&gt; $q, # defaults to CGI-&gt;new(),
    up_table   =&gt; 'uploads', # defaults to &quot;uploads&quot;
    up_seq     =&gt; 'upload_id_seq',  # Required for Postgres
 );
</pre>
<dl> 
<dt>spec [required]</dt> 
<dd>The specification described the examples above. The keys correspond to form field names for upload fields. <p>The values are hash references. The simplest case is an empty hash reference, which means to just upload the image and apply no transformations.</p> <p>#####</p> <p>Each key in the hash is the corresponds to a file upload field. The values are hash references used provide options for how to transform the file, and possibly generate additional files based on it.</p> <p>Valid keys here are:</p> </dd> 
<dt>transform_method</dt> 
<dd>This is a subroutine reference. This routine can be used to transform the upload before it is stored. The first argument given to the routine will be the CGI::Uploader object. The second will be a full path to a file name containing the upload. <p>Additional arguments can be passed to the subroutine using &quot;params&quot;, as in the example above. But don't do that, it's ugly. If you need a custom transform method, write a little closure for it like this:</p>  <pre>  sub my_transformer {
      my %args = @_;
      return sub {
          my ($self, $file) = shift;
          # do something with $file and %args here...
          return $path_to_new_file_i_made;
      }
    </pre> <p>Then in the spec you can put:</p>  <pre> transform_method =&gt; my_tranformer(%args),
    </pre> <p>It must return a full path to a transformed file.</p> <p>}</p> </dd> 
<dt>params (DEPRECATED)</dt> 
<dd><b>NOTE:</b> Using a closure based interface provides a cleaner alternative to using params. See CGI::Uploader::Transform::ImageMagick for an example. <p>Used to pass additional arguments to &quot;transform_method&quot;. See above.</p> <p>Each method used may have additional documentation about parameters that can be passed to it.</p> </dd> 
<dt>gen_files</dt> 
<dd>A hash reference to describe files generated from a particular upload. The keys are unique identifiers for the generated files. The values are code references (usually closures) that prove a transformation for the file. See CGI::Uploader::Transform::ImageMagick for an an example. <p>An older interface for &quot;gen_files&quot; is deprecated. For that, the values are hashrefs, containing keys named &quot;transform_method&quot; and &quot;params&quot;, which work as described above to generate a transformed version of the file.</p> </dd> 
<dt>updir_url [required]</dt> 
<dd>URL to upload storage directory. Should not include a trailing slash.</dd> 
<dt>updir_path [required]</dt> 
<dd>File system path to upload storage directory. Should not include a trailing slash.</dd> 
<dt>temp_dir</dt> 
<dd>Optional file system path to temporary directory. Default is File::Spec-&gt;<b>tmpdir()</b>. This temporary directory will also be used by gen_files during image transforms.</dd> 
<dt>dbh [required]</dt> 
<dd>DBI database handle. Required.</dd> 
<dt>query</dt> 
<dd>A CGI.pm-compatible object, used for the &quot;param&quot; and &quot;upload&quot; functions. Defaults to CGI-&gt;<b>new()</b> if omitted.</dd> 
<dt>up_table</dt> 
<dd>Name of the SQL table where uploads are stored. See example syntax above or one of the creation scripts included in the distribution. Defaults to &quot;uploads&quot; if omitted.</dd> 
<dt>up_table_map</dt> 
<dd>A hash reference which defines a mapping between the column names used in your SQL table, and those that CGI::Uploader uses. The keys are the CGI::Uploader default names. Values are the names that are actually used in your table. <p>This is not required. It simply allows you to use custom column names.</p>  <pre>  upload_id       =&gt; 'upload_id',
  mime_type       =&gt; 'mime_type',
  extension       =&gt; 'extension',
  width           =&gt; 'width',
  height          =&gt; 'height',
  gen_from_id     =&gt; 'gen_from_id',
  file_name       =&gt; 'file_name',
    </pre> <p>You may also define additional column names with a value of 'undef'. This feature is only useful if you override the extract_meta() method or pass in $shared_meta to <b>store_uploads()</b>. Values for these additional columns will then be stored by store_meta() and retrieved with fk_meta().</p> </dd> 
<dt>up_seq</dt> 
<dd>For Postgres only, the name of a sequence used to generate the upload_ids. Defaults to &quot;upload_id_seq&quot; if omitted.</dd> 
<dt>file_scheme</dt> 
<dd> <pre> file_scheme =&gt; 'md5',
    </pre> <p>&quot;file_scheme&quot; controls how file files are stored on the file system. The default is &quot;simple&quot;, which stores all the files in the same directory with names like &quot;123.jpg&quot;. Depending on your environment, this may be sufficient to store 10,000 or more files.</p> <p>As an alternative, you can specify &quot;md5&quot;, which will create three levels of directories based on the first three letters of the ID's md5 sum. The result may look like this:</p>  <pre> 2/0/2/123.jpg
    </pre> <p>This should scale well to millions of files. If you want even more control, consider overriding the build_loc() method, which is used to return the stored file path.</p> <p>Note that specifying the file storage scheme for the file system is not related to the &quot;file_name&quot; stored in the database, which is always the original uploaded file name.</p> </dd>
</dl> <h2>Basic Methods</h2>
<p>These basic methods are all you need to know to make effective use of this module.</p> <h3><b>store_uploads()</b></h3>
<pre>  my $entity = $u-&gt;store_uploads($form_data);
</pre>
<p>Stores uploaded files based on the definition given in &quot;spec&quot;.</p>
<p>Specifically, it does the following:</p>
<dl> 
<dt>o</dt> 
<dd>possibily transforms the original file according to &quot;transform_method&quot;</dd> 
<dt>o</dt> 
<dd>possibly generates additional files based on those uploaded, according to &quot;gen_files&quot;.</dd> 
<dt>o</dt> 
<dd>stores all the files on the file system</dd> 
<dt>o</dt> 
<dd>inserts upload details into the database, including upload_id, mime_type and extension. The columns 'width' and 'height' will be populated if that meta data is available.</dd>
</dl>
<p>As input, a hash reference of form data is expected. The simplest way to get this is like this:</p>

<pre> use CGI;
 my $q = new CGI;
 $form_data = $q-&gt;Vars;
</pre>
<p>However, I recommend that you validate your data with a module with Data::FormValidator, and use a hash reference of validated data, instead of directly using the CGI form data.</p>
<p>CGI::Uploader is designed to handle uploads that are included as a part of an add/edit form for an entity stored in a database. So, $form_data is expected to contain additional fields for this entity as well as the file upload fields.</p>
<p>For this reason, the &quot;store_uploads&quot; method returns a hash reference of the valid data with some transformations. File upload fields will be removed from the hash, and corresponding &quot;_id&quot; fields will be added.</p>
<p>So for a file upload field named 'img_field', the 'img_field' key will be removed from the hash and 'img_field_id' will be added, with the appropriate upload ID as the value.</p>
<p>store_uploads takes an optional second argument as well:</p>

<pre>  my $entity = $u-&gt;store_uploads($form_data,$shared_meta);
</pre>
<p>This is a hash refeference of additional meta data that you want to store for all of the images you storing. For example, you may wish to store an &quot;uploaded_user_id&quot;.</p>
<p>The keys should be column names that exist in your &quot;uploads&quot; table. The values should be appropriate data for the column. Only the key names defined by the &quot;up_table_map&quot; in new() will be used. Other values in the hash will be ignored.</p> <h3><b>delete_checked_uploads()</b></h3>
<pre> my @fk_col_names = $u-&gt;delete_checked_uploads;
</pre>
<p>This method deletes all uploads and any generated files based on form input. Both files and meta data are removed.</p>
<p>It looks through all the field names defined in &quot;spec&quot;. For an upload named <i>img_1</i>, a field named <i>img_1_delete</i> is checked to see if it has a true value.</p>
<p>A list of the field names is returned, prepended with '_id', such as:</p>

<pre> img_1_id
</pre>
<p>The expectation is that you have foreign keys with these names defined in another table. Having the names is format allows you to easily set these fields to NULL in a database update:</p>

<pre> map { $entity-&gt;{$_} = undef } @fk_names;
</pre>
<p><b>NOTE:</b> This method can not currently be used to delete a generated file by itself.</p> <h3><b>fk_meta()</b></h3>
<pre> my $href = $u-&gt;fk_meta(
    table    =&gt; $table,
    where    =&gt; \%where,
    prefixes =&gt; \@prefixes,
</pre>
<p>Returns a hash reference of information about the file, useful for passing to a templating system. Here's an example of what the contents of $href might look like:</p>

<pre> {
     file_1_id     =&gt; 523,
     file_1_url    =&gt; 'http://localhost/images/uploads/523.pdf',
 }
</pre>
<p>If the files happen to be images and have their width and height defined in the database row, template variables will be made for these as well.</p>
<p>This is going to fetch the file information from the upload table for using the row where news.item_id = 23 AND news.file_1_id = uploads.upload_id.</p>
<p>This is going to fetch the file information from the upload table for using the row where news.item_id = 23 AND news.file_1_id = uploads.upload_id.</p>
<p>The %where hash mentioned here is a SQL::Abstract where clause. The complete SQL that used to fetch the data will be built like this:</p>

<pre> SELECT upload_id as id,width,height,extension
    FROM uploads, $table
    WHERE (upload_id = ${prefix}_id AND (%where_clause_expanded here));
</pre> <h2>Class Methods</h2>
<p>These are some handy class methods that you can use without the need to first create an object using new().</p> <h3><b>upload()</b></h3>
<pre> # As a class method
 ($tmp_filename,$uploaded_mt,$file_name) =
    CGI::Uplooader-&gt;upload('file_field',$q);
 # As an object method
 ($tmp_filename,$uploaded_mt,$file_name) =
    $u-&gt;upload('file_field');
</pre>
<p>The function is responsible for actually uploading the file.</p>
<p>It can be called as a class method or an object method. As a class method, it's necessary to provide a query object as the second argument. As an object method, the query object given the constructor is used.</p>
<p>Input: <br/> - file field name</p>
<p>Output: <br/> - temporary file name <br/> - Uploaded MIME Type <br/> - Name of uploaded file (The value of the file form field)</p>
<p>Currently CGI.pm, CGI::Simple and Apache::Request and are supported.</p> <h2>Upload Methods</h2>
<p>These methods are high level methods to manage the file and meta data parts of an upload, as well its generated files. If you are doing something more complex or customized you may want to call or overide one of the below methods.</p> <h3><b>store_upload()</b></h3>
<pre> my %entity_upload_extra = $u-&gt;store_upload(
    file_field    =&gt; $file_field,
    src_file      =&gt; $tmp_filename,
    uploaded_mt   =&gt; $uploaded_mt,
    file_name     =&gt; $file_name,
    shared_meta   =&gt; $shared_meta,  # optional
    id_to_update  =&gt; $id_to_update, # optional
 );
</pre>
<p>Does all the processing for a single upload, after it has been uploaded to a temp file already.</p>
<p>It returns a hash of key/value pairs as described in &quot;<b>store_uploads()</b>&quot;.</p> <h3><b>create_store_gen_files()</b></h3>
<pre> my %gen_file_ids = $u-&gt;create_store_gen_files(
        file_field      =&gt; $file_field,
        meta            =&gt; $meta_href,
        src_file        =&gt; $tmp_filename,
        gen_from_id =&gt; $gen_from_id,
    );
</pre>
<p>This method is responsible for creating and storing any needed thumbnails.</p>
<p>Input: <br/> - file_field: file field name <br/> - meta: a hash ref of meta data, as &quot;extract_meta&quot; would produce <br/> - src_file: path to temporary file of the file upload <br/> - gen_from_id: ID of upload that generated files will be made from</p> <h3><b>delete_upload()</b></h3>
<pre>  $u-&gt;delete_upload($upload_id);
</pre>
<p>This method is used to delete the meta data and file associated with an upload. Usually it's more convenient to use &quot;delete_checked_uploads&quot; than to call this method directly.</p>
<p>This method does not delete generated files for this upload.</p> <h3><b>delete_gen_files()</b></h3>
<pre> $self-&gt;delete_gen_files($id);
</pre>
<p>Delete the generated files for a given file ID, from the file system and the database</p> <h2>Meta-data Methods</h2> <h3><b>extract_meta()</b></h3>
<pre> $meta = $self-&gt;extract_meta($tmp_filename,$file_name,$uploaded_mt);
</pre>
<p>This method extracts and returns the meta data about a file and returns it.</p>
<p>Input:</p>

<pre> - Path to file to extract meta data from
 - the name of the file (as sent through the file upload file)
 - The mime-type of the file, as supplied by the browser
</pre>
<p>Returns: a hash reference of meta data, following this example:</p>

<pre> {
         mime_type =&gt; 'image/gif',
         extension =&gt; '.gif',
         bytes     =&gt; 60234,
         file_name =&gt; 'happy.txt',
         # only for images
         width     =&gt; 50,
         height    =&gt; 50,
 }
</pre> <h3><b>store_meta()</b></h3>
<pre> my $id = $self-&gt;store_meta($file_field,$meta);
</pre>
<p>This function is used to store the meta data of a file upload.</p>
<p>Input:</p>

<pre> - file field name
 - A hashref of key/value pairs to be stored. Only the key names defined by the
   C&lt;up_table_map&gt; in C&lt;new()&gt; will be used. Other values in the hash will be
   ignored.
 - Optionally, an upload ID can be passed, causing an 'Update' to happen instead of an 'Insert'
</pre>
<p>Output: <br/> - The id of the file stored. The id is generated by <b>store_meta()</b>.</p> <h3><b>delete_meta()</b></h3>
<pre> my $dbi_rv = $self-&gt;delete_meta($id);
</pre>
<p>Deletes the meta data for a file and returns the DBI return value for this operation.</p> <h3><b>transform_meta()</b></h3>
<pre> my %meta_to_display = $u-&gt;transform_meta(
        meta   =&gt; $meta_from_db,
        prefix =&gt; 'my_field',
        prevent_browser_caching =&gt; 0,
        fields =&gt; [qw/id url width height/],
    );
</pre>
<p>Prepares meta data from the database for display.</p>
<p>Input: <br/> - meta: A hashref, as might be returned from &quot;SELECT * FROM uploads WHERE upload_id = ?&quot;</p>

<pre> - prefix: the resulting hashref keys will be prefixed with this,
   adding an underscore as well.
 - prevent_browse_caching: If set to true, a random query string
   will be added, preventing browsings from caching the image. This is very
   useful when displaying an image an 'update' page. Defaults to true.
 - fields: An arrayef of fields to format. The values here must be
   keys in the C&lt;up_table_map&gt;. Two field names are special. 'C&lt;id&gt; is
   used to denote the upload_id. C&lt;url&gt; combines several fields into
   a URL to link to the upload.
</pre>
<p>Output: <br/> - A formatted hash.</p>
<p>See &quot;<b>fk_meta()</b>&quot; for example output.</p> <h3><b>get_meta()</b></h3>
<pre> my $meta_href = $self-&gt;get_meta($id);
</pre>
<p>Returns a hashref of data stored in the uploads database table for the requested file id.</p> <h2>File Methods</h2> <h3><b>store_file()</b></h3>
<pre> $self-&gt;store_file($file_field,$tmp_file,$id,$ext);
</pre>
<p>Stores an upload file or dies if there is an error.</p>
<p>Input: <br/> - file field name <br/> - path to tmp file for uploaded image <br/> - file id, as generated by store_meta() <br/> - file extension, as discovered by <b>extract_meta()</b></p>
<p>Output: none</p> <h3><b>delete_file()</b></h3>
<pre> $self-&gt;delete_file($id);
</pre>
<p>Call from within &quot;delete_upload&quot;, this routine deletes the actual file. Dont' delete the the meta data first, you may need it build the path name of the file to delete.</p> <h2>Utility Methods</h2> <h3><b>build_loc()</b></h3>
<pre> my $up_loc = $self-&gt;build_loc($id,$ext);
</pre>
<p>Builds a path to access a single upload, relative to &quot;updir_path&quot;. This is used to both file-system and URL access. Also see the &quot;file_scheme&quot; option to new(), which affects it's behavior.</p> <h3><b>upload_field_names()</b></h3>
<pre> # As a class method
 (@file_field_names) = CGI::Uploader-&gt;upload_field_names($q);
 # As an object method
 (@file_field_names) = $u-&gt;upload_field_names();
</pre>
<p>Returns the names of all form fields which contain file uploads. Empty file upload fields may be excluded.</p>
<p>This can be useful for auto-generating a &quot;spec&quot;.</p>
<p>Input: <br/> - A query object is required as input only when called as a class method.</p>
<p>Output: <br/> - an array of the file upload field names.</p> <h3><b>spec_names()</b></h3>
<pre> $spec_names = $u-&gt;spec_names('file_field'):
</pre>
<p>With no arguments, returns an array of all the upload names defined in the spec, including any generated file names.</p>
<p>With one argument, a file field from the spec, can also be provided. It then returns that name as well as the names of any related generated files.</p> <h2>Contributing</h2>
<p>Patches, questions and feedback are welcome. I maintain CGI::Uploader using git. The public repo is here: https://github.com/markstos/CGI--Uploader</p> <h2>Author</h2>
<p>Mark Stosberg &lt;mark@summersault.com&gt;</p> <h2>Thanks</h2>
<p>A special thanks to David Manura for his detailed and persistent feedback in the early days, when the documentation was wild and rough.</p>
<p>Barbie, for the first patch.</p> <h2>License</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms as Perl itself.</p>
