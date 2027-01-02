---
title: "msencrypt(1)"
name: "msencrypt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msencrypt/"
description: "msencrypt – create an encryption key or encrypt portions of connection strings for use in mapfiles"
---

<p>msencrypt – create an encryption key or encrypt portions of connection strings for use in mapfiles</p> <h2>SYNOPSIS</h2>
<pre><code>msencrypt
[-keygen file | -key file string]</code></pre><h2>DESCRIPTION</h2>
<p><b>msencrypt</b> can create an encryption key or encrypt portions of connection strings for use in mapfiles. Typically you might want to encrypt portions of the CONNECTION parameter for a database connection. The following CONNECTIONTYPEs are supported for using this encryption method:</p>
<dl> 
<dt>•</dt> 
<dd>OGR</dd> 
<dt>•</dt> 
<dd>Oracle Spatial</dd> 
<dt>•</dt> 
<dd>PostGIS</dd> 
<dt>•</dt> 
<dd>SDE</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-keygen</b> <i>file</i></dt> 
<dd>Creates a new encryption key in <i>file</i>.</dd> 
<dt><b>-key</b> <i>file</i> <i>string</i></dt> 
<dd>Use the key in <i>file</i> to encrypt <i>string</i>.</dd>
</dl> <h2>NOTES</h2>
<p><b>Use in Mapfile</b>.</p>
<p>The location of the encryption key can be specified by two mechanisms, either by setting the environment variable MS_ENCRYPTION_KEY or using a CONFIG directive in the MAP object of your mapfile. For example:</p>

<pre>        CONFIG MS_ENCRYPTION_KEY &quot;/path/to/mykey.txt&quot;
      </pre>
<p>Use the { and } characters as delimiters for encrypted strings inside database CONNECTIONs in your mapfile. For example:</p>

<pre>        CONNECTIONTYPE ORACLESPATIAL
        CONNECTION &quot;user/{MIIBugIBAAKBgQCP0Yj+Seh8==}@service&quot;
      </pre> <h2>EXAMPLE</h2>
<pre>        LAYER
          NAME &quot;provinces&quot;
          TYPE POLYGON
          CONNECTIONTYPE POSTGIS
          CONNECTION &quot;host=127.0.0.1 dbname=gmap user=postgres password=iluvyou18 port=5432&quot;
          DATA &quot;the_geom FROM province using SRID=42304&quot;
          STATUS DEFAULT
          CLASS
            NAME &quot;Countries&quot;
            COLOR 255 0 0
          END
        END
      </pre>
<p>Here are the steps to encrypt the password in the above connection:</p>
<dl> 
<dt>1.</dt> 
<dd>Generate an encryption key (note that this key should not be stored anywhere within your web server's accessible directories):</dd>
</dl>

<pre>        msencrypt -keygen &quot;/home/user/mykey.txt&quot;
        </pre>
<p>And this generated key file might contain something like:</p>

<pre>        2137FEFDB5611448738D9FBB1DC59055
        </pre>
<dl> 
<dt>2.</dt> 
<dd>Encrypt the connection's password using that generated key:</dd>
</dl>

<pre> 
        msencrypt -key &quot;/home/user/mykey.txt&quot; &quot;iluvyou18&quot;
        </pre>
<p>Which returns the password encrypted, at the commandline (you'll use it in a second):</p>

<pre>        3656026A23DBAFC04C402EDFAB7CE714
        </pre>
<dl> 
<dt>3.</dt> 
<dd>Edit the mapfile to make sure the 'mykey.txt' can be found, using the &quot;MS_ENCRYPTION_KEY&quot; environment variable. The CONFIG parameter inside the MAP object can be used to set an environment variable inside a mapfile:</dd>
</dl>

<pre> 
        MAP
            ...
            CONFIG &quot;MS_ENCRYPTION_KEY&quot; &quot;/home/user/mykey.txt&quot;
            ...
        END #mapfile
        </pre>
<dl> 
<dt>4.</dt> 
<dd>Modify the layer's CONNECTION to use the generated password key, making sure to use the &quot;{}&quot; brackets around the key:</dd>
</dl>

<pre> 
        CONNECTION &quot;host=127.0.0.1 dbname=gmap user=postgres
                    password={3656026A23DBAFC04C402EDFAB7CE714} port=5432&quot;
        </pre>
<dl> 
<dt>5.</dt> 
<dd>Done! Give your new encrypted mapfile a try with the <b>map2img</b>(1) utility!</dd>
</dl>
