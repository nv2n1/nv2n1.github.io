---
title: "al_get_standard_path(3)"
name: "al_get_standard_path"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_standard_path/"
description: "al_get_standard_path – Allegro 5 API"
---

<p>al_get_standard_path – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_PATH *al_get_standard_path(int id)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Gets a system path, depending on the id parameter. Some of these paths may be affected by the organization and application name, so be sure to set those before calling this function.</p>
<p>The paths are not guaranteed to be unique (e.g., SETTINGS and DATA may be the same on some platforms), so you should be sure your filenames are unique if you need to avoid naming collisions. Also, a returned path may not actually exist on the file system.</p>
<dl> 
<dt>ALLEGRO_RESOURCES_PATH</dt> 
<dd>If you bundle data in a location relative to your executable, then you should use this path to locate that data. On most platforms, this is the directory that contains the executable file.</dd>
</dl> <p>If called from an OS X app bundle, then this will point to the internal resource directory (&lt;bundle.app&gt;/Contents/Resources). To maintain consistency, if you put your resources into a directory called “data” beneath the executable on some other platform (like Windows), then you should also create a directory called “data” under the OS X app bundle’s resource folder.</p>
<p>You should not try to write to this path, as it is very likely read-only.</p>
<p>If you install your resources in some other system directory (e.g., in /usr/share or C:\ProgramData), then you are responsible for keeping track of that yourself.</p> <dl> 
<dt>ALLEGRO_TEMP_PATH</dt> 
<dd>Path to the directory for temporary files.</dd> 
<dt>ALLEGRO_USER_HOME_PATH</dt> 
<dd>This is the user’s home directory. You should not normally write files into this directory directly, or create any sub folders in it, without explicit permission from the user. One practical application of this path would be to use it as the starting place of a file selector in a GUI.</dd> 
<dt>ALLEGRO_USER_DOCUMENTS_PATH</dt> 
<dd>This location is easily accessible by the user, and is the place to store documents and files that the user might want to later open with an external program or transfer to another place.</dd>
</dl> <p>You should not save files here unless the user expects it, usually by explicit permission.</p> <dl> 
<dt>ALLEGRO_USER_DATA_PATH</dt> 
<dd>If your program saves any data that the user doesn’t need to access externally, then you should place it here. This is generally the least intrusive place to store data. This path will usually not be present on the file system, so make sure to create it before writing to it.</dd> 
<dt>ALLEGRO_USER_SETTINGS_PATH</dt> 
<dd>If you are saving configuration files (especially if the user may want to edit them outside of your program), then you should place them here. This path will usually not be present on the file system, so make sure to create it before writing to it.</dd> 
<dt>ALLEGRO_EXENAME_PATH</dt> 
<dd>The full path to the executable.</dd>
</dl>
<p>Returns NULL on failure. The returned path should be freed with al_destroy_path(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_set_app_name(3alleg5), al_set_org_name(3alleg5), al_destroy_path(3alleg5), al_set_exe_name(3alleg5)</p>
