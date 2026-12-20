library(ggplot2) #Loads ggplot2

mpg <- ggplot2::mpg 

# mpg is a built in dataset in ggplot2 that info on 38 car models
  # mpg is the object created to hold this dataset data in this session and is 
  # basically an Environment variable that will be removed at closure of this 
  # session.
# Save this file (ctrl + s) and hit Run (ctrl + Enter)
  # in the R console, you can move your cursor to the specific line of code and either use 
  # the Run command in RStudio or the Ctrl + Enter (Cmd + Enter on Mac) shortcut.

# we use head() to display the data, similar to python but not same syntax
  # type head(mpg) in Console pane to see output there for quick exploration, 
  # you can also add it here to be displayed in console as part of the R script code.

#head(mpg)

#To get more of a spreadsheet “view” of the data, you can use the View() function:

#View(mpg)

mpg_plot <- ggplot(data = mpg, mapping = aes(x = displ, y = hwy)) +
  geom_point(mapping = aes(colour = class)) +
  geom_smooth(method = "lm", formula = "y ~ x")
mpg_plot
