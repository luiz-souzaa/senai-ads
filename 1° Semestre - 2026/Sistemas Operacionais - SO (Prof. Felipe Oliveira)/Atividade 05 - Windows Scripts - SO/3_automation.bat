@echo off
cls
echo.
echo.
echo                                      =+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=&echo                                                          CLEANING SIMULATOR&echo                                      =+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+==+=+=+=+=+=+
echo.
echo.
echo.
echo.
echo               _____ Generating temporary archives...
mkdir Temp_Cache
mkdir Temp_Downloads
mkdir Temp_Logs
echo.
echo.
echo               _____ Go check your directory!
echo.
echo.
echo.
echo.
echo                                      ====================================================&echo                                             Press any button to start the cleaning...&echo                                      ====================================================
pause
cls
echo.
echo.
echo               _____ Cleaning the system...
rmdir Temp_Cache
rmdir Temp_Downloads
rmdir Temp_Logs
echo.
echo.
echo                                      ====================================================&echo                                                 Cleaning finished with success!&echo                                        You can check that the directories were deleted.&echo                                      ====================================================
pause