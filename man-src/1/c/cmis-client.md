---

title: "cmis-client(1)"
name: "cmis-client"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmis-client/"
description: "______cmis-client ____ – command line CMIS client tool."
---

<p>______cmis-client ____ – command line CMIS client tool.</p> <h2>SYNOPSIS</h2>
<p>cmis-client help</p><p>cmis-client [-v] --url url://to/binding list-repos</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id repo-infos</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id show-root</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id get-content id</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id --input-file path/to/file --input-type mime/type [--input-name name.ext] set-content id</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id [--object-type some:cmistype] [--object-property prop-id=prop-value...] create-folder parent-id name</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id --input-file path/to/file --input-type mime/type [--input-name name.ext] [--object-type some:cmistype] [--object-property prop-id=prop-value...] create-document parent-id name</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id [--object-property prop-id=prop-value...] update-object object-id</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id [type-by-id] | [show-by-id] | [show-by-path] | [delete] arg...</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id [checkout] | [cancel-checkout] | [get-versions] arg</p><p>cmis-client [-v] [-u login] [-p secret] --url url://to/binding -r repo-id [--input-file path/to/file] [--input-type mime/type] [--input-name name.ext] [--object-property prop-id=prop-value...] [--major] [--message] checkin pwc id</p><h2>DESCRIPTION</h2>
<p>The <b>cmis-client</b> tool sends queries over the net to a CMIS-enabled server to access or modify its content. It is originally demonstrating what libcmis is capable of.</p> <h2>OPTIONS</h2> <h3>GLOBAL OPTIONS</h3>
<p>-v, --verbose</p>
<p>Shows a lot of information to monitor what is happening behind the scene. This helps a lot to debug libcmis.</p>
<p>--help</p>
<p>Show the help and exit. This is equivalent to use the help command.</p>
<p>--url <i>url://to/binding</i></p>
<p><i>url://to/binding</i> needs to point to the service document of either AtomPub or WebService binding.</p>
<p>-r,--repository <i>repo-id</i></p>
<p>Operate on the <i>repo-id</i> CMIS repository. If there is only one repository on the server, this parameter is not needed and that repository will be automatically selected. Use this parameter if there are several repositories on the server.</p>
<p>-u,--username <i>login</i></p>
<p>Connect as <i>login</i> to the CMIS server. If not provided connect anonymously.</p>
<p>-p,--password <i>secret</i></p>
<p>Use <i>secret</i> to authenticate on the CMIS server.</p>
<p>--no-ssl-check</p>
<p>Disables the SSL certificate verifications. Lowers the security, but may be handy to work around bad certificates like expired or self-signed ones.</p>
<p>--proxy <i>url</i></p>
<p>Use <i>url</i> as the HTTP proxy. Setting this value will override the system proxy settings.</p>
<p>--proxy-username <i>login</i></p>
<p>Use <i>login</i> to authenticate on the HTTP proxy.</p>
<p>--proxy-password <i>secret</i></p>
<p>Use <i>secret</i> to authenticate on the HTTP proxy.</p>
<p>--noproxy <i>list</i></p>
<p>Proxy settings won't apply to hostnames and domain names listed in <i>list</i>. This value is a coma separated list.</p>
<p>--oauth2-client-id <i>client_id</i></p>
<p>Application client id to use in the OAuth2 authentication flow.</p>
<p>--oauth2-client-secret <i>client_secret</i></p>
<p>Application client secret to use in the OAuth2 authentication flow.</p>
<p>--oauth2-auth-url <i>url</i></p>
<p>URL to authenticate the user in the OAuth2 authentication flow.</p>
<p>--oauth2-token-url <i>url</i></p>
<p>URL to authenticate the application in the OAuth2 authentication flow. The access and refresh tokens are provided by this URL.</p>
<p>--oauth2-redirect-uri <i>uri</i></p>
<p>URI where the OAuth2 authentication flow will redirect after a sucessful authentication.</p>
<p>--oauth2-scope <i>scope</i></p>
<p>Requested scope to access in the OAuth2 authentication flow.</p> <h3>MODIFICATION OPERATIONS OPTIONS</h3>
<p>--input-file <i>path/to/file</i></p>
<p>Upload <i>path/to/file</i> as the new content stream of the object.</p>
<p>--input-type <i>mime/type</i></p>
<p>Set the mime type of the new content stream of the object to <i>mime/type</i>.</p>
<p>--input-name <i>name.ext</i></p>
<p>Set the remote content stream filename of the new content stream of the object to <i>name.ext</i>.</p>
<p>--object-type <i>some:cmistype</i></p>
<p>Set the object type of the CMIS object to be created to <i>some:cmistype</i>. This is the equivalent of --object-property cmis:objectTypeId=some:cmistype.</p>
<p>--object-property <i>prop-id=prop-value</i></p>
<p>Set a property to be updated or added to the CMIS object. <i>prop-id</i> is the property definition id and <i>prop-value</i> is the value to set on it.</p>
<p>--major</p>
<p>Create a major version when performing a checkin.</p>
<p>-m, --message <i>message</i></p>
<p>Set the checking message.</p> <h3>COMMANDS</h3>
<p>help</p>
<p>Show the help and exit.</p>
<p>list-repos</p>
<p>List the repositories available on the server.</p>
<p>repo-infos</p>
<p>Displays the informations and capabilities of the selected repository</p>
<p>show-root</p>
<p>Displays the root node infos and children.</p>
<p>get-content <i>id</i></p>
<p>Download the content of the CMIS object corresponding to <i>id</i> in the current directory.</p>
<p>set-content <i>id</i></p>
<p>Upload a file as the content stream of the CMIS object corresponding to <i>id</i>.</p>
<p>create-folder <i>parent-id name</i></p>
<p>Create a sub folder in folder <i>parent-id</i> named <i>name</i>. The default type of the folder to create is cmis:folder, but this can be changed using --object-type option.</p>
<p>create-document <i>parent-id name</i></p>
<p>Create a document in folder <i>parent-id</i> named <i>name</i>. The default type of the document to create is cmis:document, but this can be changed using --object-type option.</p><p>Note that the --input-file and --input-type may be mandatory, depending on the type of the document to create and its constraints.</p> <p>update-object <i>object-id</i></p>
<p>Replace the writeable properties given with --object-property option on the object matching id <i>object-id</i>.</p>
<p>type-by-id <i>arg...</i></p>
<p>Displays the infos and children (if any) of all the CMIS types corresponding to the listed ids.</p>
<p>show-by-id <i>arg...</i></p>
<p>Displays the infos and children (if any) of all the CMIS objects corresponding to the listed ids.</p>
<p>show-by-path <i>arg...</i></p>
<p>Displays the infos and children (if any) of all the CMIS objects corresponding to the listed paths.</p>
<p>delete <i>arg...</i></p>
<p>Deletes the CMIS objects corresponding to the listed ids. If the node is a folder, its content will be removed as well.</p>
<p>checkout <i>arg</i></p>
<p>Checkout the document corresponding to the provided id and display the infos of the created private working copy.</p>
<p>cancel-checkout <i>arg</i></p>
<p>Cancel the Private Working Copy corresponding to the node id.</p>
<p>get-versions <i>arg</i></p>
<p>Display the versions (if any) of all the CMIS object corresponding to the provided id.</p>
<p>checkin <i>arg</i></p>
<p>Check in the private working copy corresponding to the provided id and display the infos of the resulting document. Use the --major and --message options to define the version to create and the commit to associate to it. Note that repositories without the ability to update the private working copies will need the --input-file, --input-type and --object-property options.</p> <h2>USAGE</h2>
<p>Displays the root node of repository A1:</p>
<p><b>cmis-client</b> -r A1 --url http://localhost/atom show-root</p>
<p>Displays the nodes with id 133 and 116 of repository A1:</p>
<p><b>cmis-client</b> -r A1 --url http://localhost/atom show-by id 133 116</p> <h2>AUTHOR</h2>
<p>Cédric Bosdonnat</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>https://github.com/tdf/libcmis/issues</b>&gt;.</p>
