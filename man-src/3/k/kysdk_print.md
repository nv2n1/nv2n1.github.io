---
title: "kysdk_Print(3)"
name: "kysdk_print"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_print/"
description: "kysdk.Print – 获取打印信息 主要用来生成本地的所有打印机(包含可用打印机和不可用打印机)、获取本地的所有可用打印机(打印机处于idle状态)、 设置打印参数，每次设置会清除之前设置打印参数,这个设置是全局设置，设置了之后所有打印机都会用这个参数进行打印、 下载网络文件、打印本地文件、清除某个打印机的所有打印队列、获取当前打印机状态(状态不是实时更新)、..."
---

<p>kysdk.Print – 获取打印信息 主要用来生成本地的所有打印机(包含可用打印机和不可用打印机)、获取本地的所有可用打印机(打印机处于idle状态)、 设置打印参数，每次设置会清除之前设置打印参数,这个设置是全局设置，设置了之后所有打印机都会用这个参数进行打印、 下载网络文件、打印本地文件、清除某个打印机的所有打印队列、获取当前打印机状态(状态不是实时更新)、 获取当前打印任务状态（发送打印任务之后下需要等待一会再获取状态,状态不是实时更新）、获取url内的文件名</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getPrinterList (self) 获取本地的所有打印机(包含可用打印机和不可用打印机) def getPrinterAvailableList (self) 获取本地的所有可用打印机(打印机处于idle状态) def setPrinterOptions (self, num, paper_type, cups, option) 设置打印参数，每次设置会清除之前设置打印参数,这个设置是全局设置，设置了之后所有打印机都会用这个参数进行打印 def getPrinterPrintLocalFile (self, print_name, file_path) 打印本地文件 def getPrinterCancelAllJobs (self, print_name) 清除某个打印机的所有打印队列 def getPrinterStatus (self, print_name) 获取当前打印机状态(状态不是实时更新) def getPrinterFilename (self, url) 获取url内的文件名 def getPrinterJobStatus (self, print_name, jobid) 获取当前打印任务状态（发送打印任务之后下需要等待一会再获取状态,状态不是实时更新） def getPrinterDownloadRemoteFile (self, url, path) 下载网络文件</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取打印信息 主要用来生成本地的所有打印机(包含可用打印机和不可用打印机)、获取本地的所有可用打印机(打印机处于idle状态)、 设置打印参数，每次设置会清除之前设置打印参数,这个设置是全局设置，设置了之后所有打印机都会用这个参数进行打印、 下载网络文件、打印本地文件、清除某个打印机的所有打印队列、获取当前打印机状态(状态不是实时更新)、 获取当前打印任务状态（发送打印任务之后下需要等待一会再获取状态,状态不是实时更新）、获取url内的文件名</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Print.getPrinterAvailableList ( self)</h3>
<p>获取本地的所有可用打印机(打印机处于idle状态)</p>
<p><b>Returns</b></p>
<p>本地的所有可用打印机名称列表</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Print.getPrinterCancelAllJobs ( self, print_name)</h3>
<p>清除某个打印机的所有打印队列</p>
<p><b>Parameters</b></p>
<p><i>print_name</i> 打印机名</p>
<p><b>Returns</b></p>
<p>成功返回0,失败返回-1</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Print.getPrinterDownloadRemoteFile ( self, url, path)</h3>
<p>下载网络文件</p>
<p><b>Parameters</b></p>
<p><i>url</i> 要打印的url
<br/>
<i>path</i> 保存的文件路径</p>
<p><b>Returns</b></p>
<p>打印作业的id</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Print.getPrinterFilename ( self, url)</h3>
<p>获取url内的文件名</p>
<p><b>Parameters</b></p>
<p><i>url</i> 路径</p>
<p><b>Returns</b></p>
<p>解析出来的函数名</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Print.getPrinterJobStatus ( self, print_name, jobid)</h3>
<p>获取当前打印任务状态（发送打印任务之后下需要等待一会再获取状态,状态不是实时更新）</p>
<p><b>Parameters</b></p>
<p><i>print_name</i> 打印机名
<br/>
<i>jobid</i> 打印作业的id</p>
<p><b>Returns</b></p>
<p>状态码</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Print.getPrinterList ( self)</h3>
<p>获取本地的所有打印机(包含可用打印机和不可用打印机)</p>
<p><b>Returns</b></p>
<p>地的所有打印机名称列表</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Print.getPrinterPrintLocalFile ( self, print_name, file_path)</h3>
<p>打印本地文件</p>
<p><b>Parameters</b></p>
<p><i>print_name</i> 打印机名
<br/>
<i>file_path</i> 文件绝对路径</p>
<p><b>Returns</b></p>
<p>打印作业的id</p>
<p>@notice 虽然支持多种格式的打印，但是打印除pdf之外的格式打印的效果都不够好，建议打印pdf格式的文件 打印机处于stop状态函数返回0 格式不对的文件可以成功创建打印任务，但是打印不出来。什么叫格式不对，举个例子，比如当前要打印日志文件a.log, 然后把a.log改名叫a.pdf,这个时候a.pdf就变成了格式不对的文件，打印不出来了</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Print.getPrinterStatus ( self, print_name)</h3>
<p>获取当前打印机状态(状态不是实时更新)</p>
<p><b>Parameters</b></p>
<p><i>print_name</i> 打印机名</p>
<p><b>Returns</b></p>
<p>状态码</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Print.setPrinterOptions ( self, num, paper_type, cups, option)</h3>
<p>设置打印参数，每次设置会清除之前设置打印参数,这个设置是全局设置，设置了之后所有打印机都会用这个参数进行打印</p>
<p><b>Parameters</b></p>
<p><i>num</i> cups属性，一张纸打印几页，如2 4等
<br/>
<i>paper_type</i> cups属性，纸张类型，如A4
<br/>
<i>cups</i> cups属性，如lrtb
<br/>
<i>option</i> cups属性，单面如one-sided，双面如two-sided-long-edge(长边翻转),two-sided-short-edge(短边翻转)</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
