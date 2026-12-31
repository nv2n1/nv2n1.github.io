---

title: "flickcurl(1)"
name: "flickcurl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flickcurl/"
description: "flickcurl – call Flickr API"
---

<p>flickcurl – call Flickr API</p> <h2>SYNOPSIS</h2>
<pre><code>flickcurl -a FROB
flickcurl [-d DELAY] [-h] [-o FILE] [-q] [-v] [-V] [commands] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>flickcurl</b> is a utility program to call the Flickr APIs via the flickcurl library. Run <i>flickcurl -h</i> to get a list of the supported commands and their arguments.</p>
<p>The program requires configuring before use to work with the Flickr APIs. Run <b>flickcurl</b> without any options to get the instructions for registering the application and creating the initial configuration file <i>~/.flickcurl.conf</i> from the registration information.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-a <i>FROB</i>, --auth <i>FROB</i></b></dt> 
<dd>Authenticate with a <i>FROB</i> and update the authentication file. The program will exit after updating the file.</dd> 
<dt><b>-d <i>DELAY</i>, --delay <i>DELAY</i></b></dt> 
<dd>Set delay between requests to <i>DELAY</i> milliseconds.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options and exit.</dd> 
<dt><b>-o <i>FILE</i>, --output <i>FILE</i></b></dt> 
<dd>Write the results of format feed API calls to <i>FILE</i></dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Display less information while the program runs.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display the version of the program and exit.</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Display more information while the program runs.</dd>
</dl> <h2>COMMANDS</h2>
<p>In the following list of commands: <br/> <i>PER-PAGE</i> is photos per result page or '-' for default (10) <br/> <i>PAGE</i> is result page number or '-' for default (1 = first page)</p>
<dl> 
<dt><b>activity.userComments</b> <i>[PER-PAGE [PAGE]]</i></dt> 
<dd>Get photos commented on by the caller.</dd> 
<dt><b>activity.userPhotos</b> <i>[TIMEFRAME [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get recent activity on the caller's photos.</dd> 
<dt><b>auth.checkToken</b> <i>TOKEN</i></dt> 
<dd>Get the credentials attached to an authentication TOKEN.</dd> 
<dt><b>auth.getFrob</b> <i></i></dt> 
<dd>Get a frob to be used during authentication.</dd> 
<dt><b>auth.getFullToken</b> <i>MINI-TOKEN</i></dt> 
<dd>Get the full authentication token for MINI-TOKEN.</dd> 
<dt><b>auth.getToken</b> <i>TOKEN</i></dt> 
<dd>Get the auth token for the FROB, if one has been attached.</dd> 
<dt><b>blogs.getList</b> <i></i></dt> 
<dd>Get a list of configured blogs for the calling user.</dd> 
<dt><b>blogs.getServices</b> <i></i></dt> 
<dd>Get a list of blog services.</dd> 
<dt><b>blogs.postPhoto</b> <i>BLOG-ID PHOTO-ID TITLE DESCRIPTION [BLOG-PASSWORD]</i></dt> 
<dd>Post PHOTO-ID to blog BLOG-ID with TITLE, DESCRIPTION and optional password.</dd> 
<dt><b>collections.getInfo</b> <i>COLLECTION-ID</i></dt> 
<dd>Get information on collection COLLECTION-ID</dd> 
<dt><b>collections.getTree</b> <i>[COLLECTION-ID|- [USER-ID|-]]</i></dt> 
<dd>Get tree of collections COLLECTION-ID for USER-ID</dd> 
<dt><b>commons.getInstitutions</b> <i></i></dt> 
<dd>Get list of institutions</dd> 
<dt><b>contacts.getList</b> <i>[FILTER [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get a list of contacts with optional FILTER</dd> 
<dt><b>contacts.getListRecentlyUploaded</b> <i>[DATE-LAST-UPLOAD [FILTER]]</i></dt> 
<dd>Get a list of recent uploading contacts since DATE-LAST-UPLOAD with optional FILTER</dd> 
<dt><b>contacts.getPublicList</b> <i>USER-NSID [PER-PAGE [PAGE]]</i></dt> 
<dd>Get the contact list for user USER-NSID</dd> 
<dt><b>contacts.getTaggingSuggestions</b> <i>[PER_PAGE [PAGE [INCLUDE-SELF [INCLUDE-ADDRESS-BOOK]]]]</i></dt> 
<dd>Get tagging suggestions</dd> 
<dt><b>favorites.add</b> <i>PHOTO-ID</i></dt> 
<dd>Adds PHOTO-ID to the current user's favorites.</dd> 
<dt><b>favorites.getContext</b> <i>PHOTO-ID USER-NSID [NUM-PREV [NUM-NEXT [EXTRAS]]]</i></dt> 
<dd>Get context photos around USER-ID's favorite PHOTO-ID.</dd> 
<dt><b>favorites.getList</b> <i>USER-NSID [PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get a list of USER-NSID's favorite photos.</dd> 
<dt><b>favorites.getPublicList</b> <i>USER-NSID [PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get a list of USER-NSID's favorite public photos.</dd> 
<dt><b>favorites.remove</b> <i>PHOTO-ID</i></dt> 
<dd>Removes PHOTO-ID to the current user's favorites.</dd> 
<dt><b>galleries.addPhoto</b> <i>GALLERY-ID PHOTO-ID TEXT</i></dt> 
<dd>Add photo PHOTO-ID to galleries GALLERY-ID with TEXT</dd> 
<dt><b>galleries.create</b> <i>TITLE [DESCRIPTION [PRIMARY-PHOTO-ID]</i></dt> 
<dd>Create a new gallery with TITLE, DESCRIPTION and PRIMARY-PHOTO_ID.</dd> 
<dt><b>galleries.editMeta</b> <i>GALLERY-ID TITLE [DESCRIPTION]</i></dt> 
<dd>Set the TITLE and/or DESCRIPTION of a GALLERY-ID.</dd> 
<dt><b>galleries.editPhoto</b> <i>GALLERY-ID PHOTO-ID COMMENT</i></dt> 
<dd>Set the COMMENT for PHOTO-ID in GALLERY-ID.</dd> 
<dt><b>galleries.editPhotos</b> <i>GALLERY-ID PRIMARY-PHOTO-ID PHOTO-IDS,...</i></dt> 
<dd>Set the PHOTO-IDs of a GALLERY-ID and PRIMARY-PHOTO-ID.</dd> 
<dt><b>galleries.getInfo</b> <i>GALLERY-ID</i></dt> 
<dd>Get information about GALLERY-ID.</dd> 
<dt><b>galleries.getList</b> <i>USER-ID [PER-PAGE [PAGE]]</i></dt> 
<dd>Get list of galleries for a USER-ID with optional paging</dd> 
<dt><b>galleries.getListForPhoto</b> <i>PHOTO-ID [PER-PAGE [PAGE]]</i></dt> 
<dd>Get list of galleries PHOTO-ID appears in with optional paging</dd> 
<dt><b>galleries.getPhotos</b> <i>GALLERY-ID [EXTRAS [PER-PAGE [PAGE [FORMAT]]]]</i></dt> 
<dd>Get the list of photos in GALLERY-ID with options.</dd> 
<dt><b>getphotoid</b> <i>IMAGE-URL</i></dt> 
<dd>Get the photo id from a raw flickr farm IMAGE-URL</dd> 
<dt><b>groups.browse</b> <i>[CAT-ID]</i></dt> 
<dd>Browse groups below category CAT-ID (or root).</dd> 
<dt><b>groups.getInfo</b> <i>GROUP-ID [LANG]</i></dt> 
<dd>Get information on group GROUP-ID with language LANG.</dd> 
<dt><b>groups.join</b> <i>GROUP-ID [ACCEPT-RULES]</i></dt> 
<dd>Join a group GROUP-ID with optional accepting of rules.</dd> 
<dt><b>groups.joinRequest</b> <i>GROUP-ID MESSAGE ACCEPT-RULES</i></dt> 
<dd>Request to join a group GROUP-ID using MESSAGE and accept rules.</dd> 
<dt><b>groups.leave</b> <i>GROUP-ID [DELETE-PHOTOS]</i></dt> 
<dd>Leave a group GROUP-ID and optionally delete photos.</dd> 
<dt><b>groups.members.getList</b> <i>GROUP-ID [MEMBER-TYPES [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get list of MEMBER-TYPES types members of group GROUP-ID.</dd> 
<dt><b>groups.pools.add</b> <i>PHOTO-ID GROUP-ID</i></dt> 
<dd>Add PHOTO-ID in GROUP-ID pool.</dd> 
<dt><b>groups.pools.getContext</b> <i>PHOTO-ID GROUP-ID</i></dt> 
<dd>Get next and previous photos for PHOTO-ID in GROUP-ID pool.</dd> 
<dt><b>groups.pools.getGroups</b> <i>[PER-PAGE [PAGE]]</i></dt> 
<dd>Get list of groups a user can add to.</dd> 
<dt><b>groups.pools.getPhotos</b> <i>GROUP-ID [PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get list of photos in GROUP-ID.</dd> 
<dt><b>groups.pools.remove</b> <i>PHOTO-ID GROUP-ID</i></dt> 
<dd>Remove PHOTO-ID from group GROUP-ID.</dd> 
<dt><b>groups.search</b> <i>TEXT [PER-PAGE [PAGE]]</i></dt> 
<dd>Search for groups matching TEXT paging PER-PAGE and PAGE.</dd> 
<dt><b>interestingness.getList</b> <i>[PARAMS]</i></dt> 
<dd>Get interesting photos with optional parameters <br/> date DATE <br/> extras EXTRAS <br/> per-page PER-PAGE <br/> page PAGE <br/> format FORMAT</dd> 
<dt><b>machinetags.getNamespaces</b> <i>[PREDICATE [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get a list of namespaces with optional PREDICATE</dd> 
<dt><b>machinetags.getPairs</b> <i>[NAMESPACE [PREDICATE [PER-PAGE [PAGE]]]]</i></dt> 
<dd>Get a list of unique NAMESPACE and PREDICATE pairs</dd> 
<dt><b>machinetags.getPredicates</b> <i>[NAMESPACE [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get a list of unique predicates optionally by NAMESPACE</dd> 
<dt><b>machinetags.getRecentValues</b> <i>[NAMESPACE|- [PREDICATE|- [ADDED-SINCE]]]</i></dt> 
<dd>Get a list of recent machinetags for NAMESPACE and PREDICATE since ADDED-SINCE</dd> 
<dt><b>machinetags.getValues</b> <i>NAMESPACE PREDICATE [PER-PAGE [PAGE]]</i></dt> 
<dd>Get a list of unique values for a NAMESPACE and PREDICATE</dd> 
<dt><b>oauth.create</b> <i>[CALLBACK]</i></dt> 
<dd>Create OAuth request token/secret pair and show the authentication URL</dd> 
<dt><b>oauth.upgrade</b> <i></i></dt> 
<dd>Upgrade legacy authentication to OAuth</dd> 
<dt><b>oauth.verify</b> <i>REQUEST-TOKEN REQUEST-TOKEN-SECRET VERIFIER</i></dt> 
<dd>Verify an OAuth request from `oauth.create'</dd> 
<dt><b>panda.getList</b> <i></i></dt> 
<dd>get the current list of pandas</dd> 
<dt><b>panda.getPhotos</b> <i>PANDA</i></dt> 
<dd>ask a PANDA for a list of recent public and safe photos</dd> 
<dt><b>people.findByEmail</b> <i>EMAIL</i></dt> 
<dd>get a user's NSID from their EMAIL address</dd> 
<dt><b>people.findByUsername</b> <i>USERNAME</i></dt> 
<dd>get a user's NSID from their USERNAME</dd> 
<dt><b>people.getGroups</b> <i>USER-ID [GROUP-EXTRAS]</i></dt> 
<dd>Get list of groups USER-ID is a member of</dd> 
<dt><b>people.getInfo</b> <i>USER-NSID</i></dt> 
<dd>Get information about one person with id USER-NSID</dd> 
<dt><b>people.getPhotos</b> <i>USER-NSID</i></dt> 
<dd>Get photos from user USER-NSID with optional parameters <br/> safe-search 1-3 <br/> min-upload-date DATE <br/> max-upload-date DATE <br/> min-taken date DATE <br/> max-taken-date DATE <br/> content-type 1-7 <br/> privacy-filter 1-5 <br/> per-page PER-PAGE <br/> page PAGE <br/> format FORMAT</dd> 
<dt><b>people.getPhotosOf</b> <i>USER-NSID [PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get public photos of a user USER-NSID</dd> 
<dt><b>people.getPublicGroups</b> <i>USER-NSID</i></dt> 
<dd>Get list of public groups a user is a member of</dd> 
<dt><b>people.getPublicPhotos</b> <i>USER-NSID [PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get public photos for a user USER-NSID</dd> 
<dt><b>people.getUploadStatus</b> <i></i></dt> 
<dd>Get calling user upload status</dd> 
<dt><b>photos.addTags</b> <i>PHOTO-ID TAGS</i></dt> 
<dd>Add TAGS to a PHOTO-ID.</dd> 
<dt><b>photos.comments.addComment</b> <i>PHOTO-ID TEXT</i></dt> 
<dd>Add a photo comment TEXT to PHOTO-ID.</dd> 
<dt><b>photos.comments.deleteComment</b> <i>COMMENT-ID</i></dt> 
<dd>Delete a photo comment COMMENT-ID.</dd> 
<dt><b>photos.comments.editComment</b> <i>COMMENT-ID TEXT</i></dt> 
<dd>Edit a photo comment COMMENT-ID to have new TEXT.</dd> 
<dt><b>photos.comments.getList</b> <i>PHOTO-ID</i></dt> 
<dd>Get the comments for a photo PHOTO-ID.</dd> 
<dt><b>photos.comments.getRecentForContacts</b> <i>[PARAMS]</i></dt> 
<dd>Get the list of photos for user contacts with recent comments <br/> since DATE-LAST-COMMENT filter CONTACTS-FILTER <br/> per-page PER-PAGE page PAGE format FORMAT</dd> 
<dt><b>photos.delete</b> <i>PHOTO-ID</i></dt> 
<dd>Delete a PHOTO-ID.</dd> 
<dt><b>photos.geo.getLocation</b> <i>PHOTO-ID</i></dt> 
<dd>Get the geo location for a photo PHOTO-ID.</dd> 
<dt><b>photos.geo.getPerms</b> <i>PHOTO-ID</i></dt> 
<dd>Get the geo perms for a photo PHOTO-ID.</dd> 
<dt><b>photos.geo.removeLocation</b> <i>PHOTO-ID</i></dt> 
<dd>Remove the location for a photo PHOTO-ID.</dd> 
<dt><b>photos.geo.setLocation</b> <i>PHOTO-ID LAT LONG ACCURACY</i></dt> 
<dd>Set the location for a photo PHOTO-ID.</dd> 
<dt><b>photos.geo.setPerms</b> <i>PHOTO-ID IS-PUBLIC IS-CONTACT IS-FRIEND IS-FAMILY</i></dt> 
<dd>Set the geo perms for a photo PHOTO-ID.</dd> 
<dt><b>photos.getAllContexts</b> <i>PHOTO-ID</i></dt> 
<dd>Get all visible sets and pools the PHOTO-ID belongs to.</dd> 
<dt><b>photos.getContactsPhotos</b> <i></i></dt> 
<dd>Get a list of recent photos from the calling users' contacts</dd> 
<dt><b>photos.getContactsPublicPhotos</b> <i>USER-NSID [FORMAT]</i></dt> 
<dd>Get a list of recent public photos from USER-NSID's contacts</dd> 
<dt><b>photos.getContext</b> <i>PHOTO-ID</i></dt> 
<dd>Get next and previous photos for a PHOTO-ID in a photostream.</dd> 
<dt><b>photos.getCounts</b> <i>DATES TAKEN-DATES</i></dt> 
<dd>Get the counts for a set of DATES or TAKEN-DATES.</dd> 
<dt><b>photos.getExif</b> <i>PHOTO-ID</i></dt> 
<dd>Get EXIF information about one photo with id PHOTO-ID</dd> 
<dt><b>photos.getFavorites</b> <i>PHOTO-ID [PER-PAGE [PAGE]]</i></dt> 
<dd>Get favourites information about one photo with id PHOTO-ID</dd> 
<dt><b>photos.getInfo</b> <i>PHOTO-ID [SECRET]</i></dt> 
<dd>Get information about one photo PHOTO-ID with optional SECRET</dd> 
<dt><b>photos.getNotInSet</b> <i>[PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get list of photos that are not in any set</dd> 
<dt><b>photos.getPerms</b> <i>PHOTO-ID</i></dt> 
<dd>Get a photo viewing and commenting permissions</dd> 
<dt><b>photos.getRecent</b> <i>[PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get list of recent photos</dd> 
<dt><b>photos.getSizes</b> <i>PHOTO-ID</i></dt> 
<dd>Get sizes of a PHOTO-ID</dd> 
<dt><b>photos.getUntagged</b> <i>[PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get list of photos that are not tagged</dd> 
<dt><b>photos.getWithGeoData</b> <i>[PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get list of photos that have geo data</dd> 
<dt><b>photos.getWithoutGeoData</b> <i>[PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get list of photos that do not have geo data</dd> 
<dt><b>photos.licenses.getInfo</b> <i></i></dt> 
<dd>Get list of available photo licenses</dd> 
<dt><b>photos.licenses.setLicense</b> <i>PHOTO-ID LICENSE-ID</i></dt> 
<dd>Get photo PHOTO-ID license to LICENSE-ID</dd> 
<dt><b>photos.notes.add</b> <i>PHOTO-ID X Y W H TEXT</i></dt> 
<dd>Add a note (X, Y, W, H, TEXT) to a photo with id PHOTO-ID</dd> 
<dt><b>photos.notes.delete</b> <i>NOTE-ID</i></dt> 
<dd>Delete a note with id NOTE-ID</dd> 
<dt><b>photos.notes.edit</b> <i>NOTE-ID X Y W H TEXT</i></dt> 
<dd>Edit note NOTE-ID to (X, Y, W, H, TEXT)</dd> 
<dt><b>photos.people.add</b> <i>PHOTO-ID USER-ID X Y W H</i></dt> 
<dd>Mark USER-ID appearing in PHOTO-ID at (X, Y, W, H)</dd> 
<dt><b>photos.people.delete</b> <i>PHOTO-ID USER-ID</i></dt> 
<dd>Mark USER-ID as not appearing in PHOTO-ID</dd> 
<dt><b>photos.people.deleteCoords</b> <i>PHOTO-ID USER-ID</i></dt> 
<dd>Mark USER-ID as not appearing at coordinates in PHOTO-ID</dd> 
<dt><b>photos.people.editCoords</b> <i>PHOTO-ID USER-ID X Y W H</i></dt> 
<dd>Update USER-ID appearing in PHOTO-ID to coords (X, Y, W, H)</dd> 
<dt><b>photos.people.getList</b> <i>PHOTO-ID</i></dt> 
<dd>Get list of users appearing in PHOTO-ID</dd> 
<dt><b>photos.recentlyUpdated</b> <i>MIN-DATE [PER-PAGE [PAGE [FORMAT]]]</i></dt> 
<dd>Get list of photos that were recently updated</dd> 
<dt><b>photos.removeTag</b> <i>PHOTO-ID TAG-ID</i></dt> 
<dd>Remove a tag TAG-ID from a photo.</dd> 
<dt><b>photos.search</b> <i>[PARAMS] tags TAGS...</i></dt> 
<dd>Search for photos/videos with many optional parameters <br/> user USER <br/> tag-mode any|all <br/> text TEXT <br/> (min|max)-(upload|taken)-date DATE <br/> license LICENSE <br/> privacy PRIVACY <br/> bbox a,b,c,d <br/> sort date-(posted|taken)-(asc|desc)|interestingness-(desc|asc)|relevance <br/> accuracy 1-16 <br/> safe-search 1-3 <br/> type 1-4 <br/> machine-tags TAGS <br/> machine-tag-mode any|all <br/> group-id ID <br/> place-id ID <br/> extras EXTRAS <br/> per-page PER-PAGE <br/> page PAGES <br/> media all|photos|videos <br/> has-geo <br/> lat LAT lon LON radius RADIUS radius-units km|mi <br/> contacts (all|ff) <br/> format FORMAT <br/> woeid WOEID <br/> geo-context 1-2 <br/> in-commons <br/> in-gallery</dd> 
<dt><b>photos.setContentType</b> <i>PHOTO-ID TYPE</i></dt> 
<dd>Set photo TYPE to one of 'photo', 'screenshot' or 'other'</dd> 
<dt><b>photos.setDates</b> <i>PHOTO-ID POSTED TAKEN GRANULARITY</i></dt> 
<dd>Set a photo POSTED date, TAKEN date with GRANULARITY</dd> 
<dt><b>photos.setMeta</b> <i>PHOTO-ID TITLE DESCRIPTION</i></dt> 
<dd>Set a photo TITLE and DESCRIPTION</dd> 
<dt><b>photos.setPerms</b> <i>PHOTO-ID IS-PUBLIC IS-FRIEND IS-FAMILY PERM-COMMENT PERM-ADDMETA</i></dt> 
<dd>Set a photo viewing and commenting permissions</dd> 
<dt><b>photos.setSafetyLevel</b> <i>PHOTO-ID SAFETY-LEVEL HIDDEN</i></dt> 
<dd>Set a photo's SAFETY-LEVEL and HIDDEN flag</dd> 
<dt><b>photos.setTags</b> <i>PHOTO-ID TAGS</i></dt> 
<dd>Set the tags for a PHOTO-ID to TAGS.</dd> 
<dt><b>photos.transform.rotate</b> <i>PHOTO-ID DEGREES</i></dt> 
<dd>Rotate PHOTO-ID by 90/180/270 DEGREES</dd> 
<dt><b>photos.upload.checkTickets</b> <i>TICKET-IDS...</i></dt> 
<dd>Get the status of upload TICKET-IDS</dd> 
<dt><b>photosets.addPhoto</b> <i>PHOTOSET-ID PHOTO-ID</i></dt> 
<dd>Add PHOTO-ID to a PHOTOSET-ID.</dd> 
<dt><b>photosets.comments.addComment</b> <i>PHOTOSET-ID TEXT</i></dt> 
<dd>Add a comment TEXT to photoset PHOTOSET-ID.</dd> 
<dt><b>photosets.comments.deleteComment</b> <i>COMMENT-ID</i></dt> 
<dd>Delete a photoset comment COMMENT-ID.</dd> 
<dt><b>photosets.comments.editComment</b> <i>COMMENT-ID TEXT</i></dt> 
<dd>Edit a photoset comment COMMENT-ID to have new TEXT.</dd> 
<dt><b>photosets.comments.getList</b> <i>PHOTOSET-ID</i></dt> 
<dd>Get the comments for a photoset PHOTOSET-ID.</dd> 
<dt><b>photosets.create</b> <i>TITLE DESCRIPTION PRIMARY-PHOTO-ID</i></dt> 
<dd>Create a photoset with TITLE, DESCRIPTION and PRIMARY-PHOTO-ID.</dd> 
<dt><b>photosets.delete</b> <i>PHOTOSET-ID</i></dt> 
<dd>Delete a photoset with PHOTOSET-ID.</dd> 
<dt><b>photosets.editMeta</b> <i>PHOTOSET-ID TITLE DESCRIPTION</i></dt> 
<dd>Set the TITLE and/or DESCRIPTION of a PHOTOSET-ID.</dd> 
<dt><b>photosets.editPhotos</b> <i>PHOTOSET-ID PRIMARY-PHOTO-ID PHOTO-IDS,...</i></dt> 
<dd>Set the PHOTO-IDs of a PHOTOSET-ID and PRIMARY-PHOTO-ID.</dd> 
<dt><b>photosets.getContext</b> <i>PHOTO-ID PHOTOSET-ID</i></dt> 
<dd>Get next and previous photos for PHOTO-ID in PHOTOSET-ID.</dd> 
<dt><b>photosets.getInfo</b> <i>PHOTOSET-ID</i></dt> 
<dd>Get information about PHOTOSET-ID.</dd> 
<dt><b>photosets.getList</b> <i>[USER-NSID]</i></dt> 
<dd>Get the list of photosets for the USER-NSID.</dd> 
<dt><b>photosets.getPhotos</b> <i>PHOTOSET-ID [EXTRAS [PRIVACY [PER-PAGE [PAGE [FORMAT]]]]]</i></dt> 
<dd>Get the list of photos in PHOTOSET-ID with options.</dd> 
<dt><b>photosets.orderSets</b> <i>PHOTOSET-IDS...</i></dt> 
<dd>Set the order of sets PHOTOSET-IDS.</dd> 
<dt><b>photosets.removePhoto</b> <i>PHOTOSET-ID PHOTO-ID</i></dt> 
<dd>Remove PHOTO-ID from PHOTOSET-ID.</dd> 
<dt><b>photosets.removePhotos</b> <i>PHOTOSET-ID PHOTO-IDS...</i></dt> 
<dd>Remove PHOTO-IDS from PHOTOSET-ID.</dd> 
<dt><b>photosets.reorderPhotos</b> <i>PHOTOSET-ID PHOTO-IDS...</i></dt> 
<dd>Reorder PHOTO-IDS from PHOTOSET-ID.</dd> 
<dt><b>photosets.setPrimaryPhoto</b> <i>PHOTOSET-ID PHOTO-ID</i></dt> 
<dd>Set photoset PHOTOSET-ID primary photo to PHOTO-ID.</dd> 
<dt><b>places.find</b> <i>TEXT</i></dt> 
<dd>Find places by TEXT query.</dd> 
<dt><b>places.findByLatLon</b> <i>LAT LON ACCURACY</i></dt> 
<dd>Find places by LAT and LON with ACCURACY 1-16.</dd> 
<dt><b>places.getChildrenWithPhotosPublic</b> <i>PLACE-ID|- [WOE-ID|-]</i></dt> 
<dd>Find child places with public photos by PLACE-ID or WOE-ID</dd> 
<dt><b>places.getInfo</b> <i>PLACE-ID|- [WOE-ID|-]</i></dt> 
<dd>Find place by PLACE-ID or WOE-ID</dd> 
<dt><b>places.getInfoByUrl</b> <i>URL</i></dt> 
<dd>Find place by place URL</dd> 
<dt><b>places.getPlaceTypes</b> <i>URL</i></dt> 
<dd>Get a list of available place types</dd> 
<dt><b>places.getShapeHistory</b> <i>PLACE-ID|- [WOE-ID|-]</i></dt> 
<dd>Get history of shapes for a place by PLACE-ID or WOE-ID</dd> 
<dt><b>places.getTopPlacesList</b> <i>PLACE-TYPE [DATE [WOE-ID|- [PLACE-ID]]]</i></dt> 
<dd>Get the top 100 most geotagged places for a DATE (or yesterday).</dd> 
<dt><b>places.placesForBoundingBox</b> <i>PLACE-TYPE MIN-LONG MIN-LAT MAX-LONG MAX-LAT</i></dt> 
<dd>Find user places of PLACE-TYPE in bbox.</dd> 
<dt><b>places.placesForContacts</b> <i>PLACE-TYPE WOE-ID|- PLACE-ID|- THRESHOLD [PARAMS]</i></dt> 
<dd>Find top 100 unique places clustered by a given PLACE-TYPE for a <br/> user's contacts with optional parameters <br/> contacts CONTACTS <br/> min-upload MIN-UPLOAD-DATE <br/> max-upload MAX-UPLOAD-DATE <br/> min-taken MIN-TAKEN-DATE <br/> max-taken MAX-TAKEN-DATE</dd> 
<dt><b>places.placesForUser</b> <i>PLACE-TYPE [WOE-ID] [PLACE-ID [THRESHOLD]]]</i></dt> 
<dd>Find user places of PLACE-TYPE.</dd> 
<dt><b>places.resolvePlaceId</b> <i>PLACE-ID / WOE-ID</i></dt> 
<dd>Find places information by PLACE-ID or WOE-ID (number).</dd> 
<dt><b>places.resolvePlaceURL</b> <i>PLACE-URL</i></dt> 
<dd>Find places information by PLACE-URL.</dd> 
<dt><b>places.tagsForPlace</b> <i>PLACE-ID|- [WOE-ID|-]</i></dt> 
<dd>Get tags for a place by PLACE-ID or WOE-ID with optional parameters <br/> min-upload MIN-UPLOAD-DATE <br/> max-upload MAX-UPLOAD-DATE <br/> min-taken MIN-TAKEN-DATE <br/> max-taken MAX-TAKEN-DATE</dd> 
<dt><b>prefs.getContentType</b> <i></i></dt> 
<dd>Get default content type preference for user.</dd> 
<dt><b>prefs.getGeoPerms</b> <i></i></dt> 
<dd>Get default privacy level for geographic info for user.</dd> 
<dt><b>prefs.getHidden</b> <i></i></dt> 
<dd>Get default hidden preference for user.</dd> 
<dt><b>prefs.getPrivacy</b> <i></i></dt> 
<dd>Get default privacy preference for user.</dd> 
<dt><b>prefs.getSafetyLevel</b> <i></i></dt> 
<dd>Get default safety level for user.</dd> 
<dt><b>reflection.getMethodInfo</b> <i>NAME</i></dt> 
<dd>Get information about an API method NAME</dd> 
<dt><b>reflection.getMethods</b> <i></i></dt> 
<dd>Get API methods</dd> 
<dt><b>replace</b> <i>FILE PHOTO-ID [async]</i></dt> 
<dd>Replace a photo PHOTO-ID with a new FILE (async)</dd> 
<dt><b>shorturi</b> <i>PHOTO-ID</i></dt> 
<dd>Get the http://flic.kr short uri for PHOTO-ID</dd> 
<dt><b>stats.getCollectionDomains</b> <i>DATE [COLLECTION-ID [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get collection domains stats</dd> 
<dt><b>stats.getCollectionReferrers</b> <i>DATE DOMAIN [COLLECTION-ID [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get collection referrers stats</dd> 
<dt><b>stats.getCollectionStats</b> <i>DATE COLLECTION-ID</i></dt> 
<dd>Get collection view count stats</dd> 
<dt><b>stats.getPhotoDomains</b> <i>DATE [PHOTO-ID [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get photo domains stats</dd> 
<dt><b>stats.getPhotoReferrers</b> <i>DATE DOMAIN [PHOTO-ID [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get photo referrers stats</dd> 
<dt><b>stats.getPhotoStats</b> <i>DATE PHOTO-ID</i></dt> 
<dd>Get photo view count stats</dd> 
<dt><b>stats.getPhotosetDomains</b> <i>DATE [PHOTOSET-ID [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get photoset domains stats</dd> 
<dt><b>stats.getPhotosetReferrers</b> <i>DATE DOMAIN [PHOTOSET-ID [PER-PAGE [PAGE]]]</i></dt> 
<dd>Get photoset referrers stats</dd> 
<dt><b>stats.getPhotosetStats</b> <i>DATE PHOTOSET-ID</i></dt> 
<dd>Get photoset view count stats</dd> 
<dt><b>stats.getPhotostreamDomains</b> <i>DATE [PER-PAGE [PAGE]]</i></dt> 
<dd>Get photostream domains stats</dd> 
<dt><b>stats.getPhotostreamReferrers</b> <i>DATE DOMAIN [PER-PAGE [PAGE]]</i></dt> 
<dd>Get photostream referrers stats</dd> 
<dt><b>stats.getPhotostreamStats</b> <i>DATE</i></dt> 
<dd>Get photostream view count stats</dd> 
<dt><b>stats.getPopularPhotos</b> <i>[DATE [SORT [PER-PAGE [PAGE [EXTRAS]]]]]</i></dt> 
<dd>Get popular photos stats</dd> 
<dt><b>stats.getTotalViews</b> <i>[DATE]</i></dt> 
<dd>Get total stats</dd> 
<dt><b>tags.getClusters</b> <i>TAG</i></dt> 
<dd>Get list of tag clusters for TAG</dd> 
<dt><b>tags.getHotList</b> <i>[PERIOD [COUNT]]</i></dt> 
<dd>Get the list of hot tags for the given PERIOD (day, week)</dd> 
<dt><b>tags.getListPhoto</b> <i>PHOTO-ID</i></dt> 
<dd>Get the tag list for a PHOTO-ID.</dd> 
<dt><b>tags.getListUser</b> <i>[USER-NSID]</i></dt> 
<dd>Get the tag list for a USER-NSID (or current user).</dd> 
<dt><b>tags.getListUserPopular</b> <i>[USER-NSID [COUNT]]</i></dt> 
<dd>Get the popular tag list for a USER-NSID (or current user).</dd> 
<dt><b>tags.getListUserRaw</b> <i>[TAG]</i></dt> 
<dd>Get the raw versions of a TAG (or all tags) for the current user.</dd> 
<dt><b>tags.getMostFrequentlyUsed</b> <i></i></dt> 
<dd>Get the most frequently used tags for the current user.</dd> 
<dt><b>tags.getRelated</b> <i>TAG</i></dt> 
<dd>Get a list of tags 'related' to TAG based on clustered usage analysis.</dd> 
<dt><b>test.echo</b> <i>KEY VALUE</i></dt> 
<dd>Test echo API call; echos KEY VALUE</dd> 
<dt><b>test.login</b> <i></i></dt> 
<dd>Test login API call: returns username</dd> 
<dt><b>test.null</b> <i>KEY VALUE</i></dt> 
<dd>Test null API call: no return</dd> 
<dt><b>upload</b> <i>FILE [PARAMS...]</i></dt> 
<dd>Upload a photo FILE with optional parameters PARAM or PARAM VALUE <br/> title TITLE <br/> description DESC <br/> safety_level 'safe' (default) or 'moderate' or 'restricted' <br/> content_type 'photo' (default) or screenshot' or 'other' <br/> hidden 'public' (default) or 'hidden' <br/> friend <br/> public <br/> family <br/> tags TAGS... [must be last param]</dd> 
<dt><b>urls.getGroup</b> <i>GROUP-ID</i></dt> 
<dd>Get the url of the group page for GROUP-ID.</dd> 
<dt><b>urls.getUserPhotos</b> <i>USER-NSID</i></dt> 
<dd>Get the url of the photo page for USER-NSID.</dd> 
<dt><b>urls.getUserProfile</b> <i>USER-NSID</i></dt> 
<dd>Get the url of the profile page for USER-NSID.</dd> 
<dt><b>urls.lookupGroup</b> <i>URL</i></dt> 
<dd>Get a group NSID from the URL to a group's page or photo pool.</dd> 
<dt><b>urls.lookupUser</b> <i>URL</i></dt> 
<dd>Get a user NSID from the URL to a user's photo</dd>
</dl> <h2>Extras Fields</h2>
<p>The <b>EXTRAS</b> parameter can take a comma-separated set of the following values</p>
<dl> 
<dt><b>date_taken</b></dt> 
<dd>Date item was taken</dd> 
<dt><b>date_upload</b></dt> 
<dd>Date item was uploaded</dd> 
<dt><b>geo</b></dt> 
<dd>Geotagging latitude, longitude and accuracy</dd> 
<dt><b>icon_server</b></dt> 
<dd>Item owner icon fields</dd> 
<dt><b>last_update</b></dt> 
<dd>Date item was last updated</dd> 
<dt><b>license</b></dt> 
<dd>Item License</dd> 
<dt><b>machine_tags</b></dt> 
<dd>Machine tags</dd> 
<dt><b>media</b></dt> 
<dd>Item Format: photo or video</dd> 
<dt><b>o_dims</b></dt> 
<dd>Original item dimensions</dd> 
<dt><b>original_format</b></dt> 
<dd>Original item secret and format</dd> 
<dt><b>owner_name</b></dt> 
<dd>Item owner ID</dd> 
<dt><b>path_alias</b></dt> 
<dd>Path alias for owner like /photos/USERNAME</dd> 
<dt><b>tags</b></dt> 
<dd>Item clean tags (safe for HTML, URLs)</dd> 
<dt><b>url_c</b></dt> 
<dd>URL of medium 800, 800 on longest size image</dd> 
<dt><b>url_m</b></dt> 
<dd>URL of small, medium size image</dd> 
<dt><b>url_n</b></dt> 
<dd>URL of small, 320 on longest side size image</dd> 
<dt><b>url_o</b></dt> 
<dd>URL of original size image</dd> 
<dt><b>url_q</b></dt> 
<dd>URL of large square 150x150 size image</dd> 
<dt><b>url_s</b></dt> 
<dd>URL of small suqare 75x75 size image</dd> 
<dt><b>url_sq</b></dt> 
<dd>URL of square size image</dd> 
<dt><b>url_t</b></dt> 
<dd>URL of thumbnail, 100 on longest side size image</dd> 
<dt><b>views</b></dt> 
<dd>Number of times item has been viewed</dd>
</dl> <h2>Photos List Feed Formats</h2>
<p>The <b>FORMAT</b> parameter can take any of the following values</p>
<dl> 
<dt><b>feed-rss_100</b></dt> 
<dd>RSS 1.0</dd> 
<dt><b>feed-rss_200</b></dt> 
<dd>RSS 2.0</dd> 
<dt><b>feed-atom_10</b></dt> 
<dd>Atom 1.0</dd> 
<dt><b>feed-georss</b></dt> 
<dd>RSS 2.0 with GeoRSS and W3C Geo for geotagged photos</dd> 
<dt><b>feed-geoatom</b></dt> 
<dd>Atom 1.0 with GeoRSS and W3C Geo for geotagged photos</dd> 
<dt><b>feed-geordf</b></dt> 
<dd>RSS 1.0 with GeoRSS and W3C Geo for geotagged photos</dd> 
<dt><b>feed-kml</b></dt> 
<dd>KML 2.1</dd> 
<dt><b>feed-kml_nl</b></dt> 
<dd>KML 2.1 network link</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flickrdf/">flickrdf</a></b>(1).</p> <h2>AUTHOR</h2>
<p>flickcurl was written by David Beckett.</p>
<p>This manual page was written by Kumar Appaiah &lt;akumar@ee.iitm.ac.in&gt;, for the Debian project (but may be used by others).</p>
