"""
--- Day 2: I Was Told There Would Be No Math ---
The elves are running low on wrapping paper, and so they need to submit an order for more. They have a list of the dimensions (length l, width w, and height h) of each present, and only want to order exactly as much as they need.

Fortunately, every present is a box (a perfect right rectangular prism), which makes calculating the required wrapping paper for each gift a little easier: find the surface area of the box, which is 2*l*w + 2*w*h + 2*h*l. The elves also need a little extra paper for each present: the area of the smallest side.

For example:

A present with dimensions 2x3x4 requires 2*6 + 2*12 + 2*8 = 52 square feet of wrapping paper plus 6 square feet of slack, for a total of 58 square feet.
A present with dimensions 1x1x10 requires 2*1 + 2*10 + 2*10 = 42 square feet of wrapping paper plus 1 square foot of slack, for a total of 43 square feet.
All numbers in the elves' list are in feet. How many total square feet of wrapping paper should they order?

"""


def parse_and_format_dimensions(input):
    """inputs: l w h values in the format lxwxh
    outputs: nothing
    returns: l,w,h

    we need a way to intelligently split our values by "x" and store each separated
    bit into its own value.
    """
    separated = input.split("x")
    return [int(s) for s in separated]


def calculate_slack(l: int, w: int, h: int):
    """

    given l, w, & h, find the area of the smallest side.

    since the shape of the presents are a box. we take the two smallest numbers
    to multiply together
    """
    # since i know we have just 3 dimensions I will slice backwards
    dims = [l, w, h]
    dims.sort()
    slack = dims[:2]
    assert len(slack) == 2
    return slack[0] * slack[1]


def calculate_surface_area(l: int, w: int, h: int):
    """
    given l, w, & h, we will compute the area value and return that back
    inputs: l,w,h = length,width,height
    outputs: nothing
    returns: area = the multiplied value of the dimension
    """
    # we can't have negative measurements, lets make sure we didn't do anything
    # horrible
    assert l > 0
    assert w > 0
    assert h > 0
    return (2 * l * w) + (2 * w * h) + (2 * l * h)


def read_input_data(path):
    with open(path, "r") as f:
        dimensions = f.read()

    dimensions = dimensions.split("\n")

    # need to remove blank item at end
    if dimensions[-1] == "":
        dimensions.pop()

    return dimensions


def calculate_ribbon(l: int, w: int, h: int):
    """
    The ribbon required to wrap a present is the shortest distance
    around its sides, or the smallest perimeter of any one face.
    Each present also requires a bow made out of ribbon as well;
    the feet of ribbon required for the perfect bow is equal to
    the cubic feet of volume of the present.
    Don't ask how they tie the bow, though; they'll never tell.

    the shortest perimeter will be a function of the two smallest sides

    to calculate the amount neede for the bow, the volume of the present is
    (l*w*h)
    """
    dims = [l, w, h]
    dims.sort()
    length_needed = dims[0] + dims[0] + dims[1] + dims[1]
    length_needed += l * w * h
    return length_needed


# --- putting it all together
if __name__ == "__main__":
    dimensions = read_input_data("./input.txt")

    # calculating area
    total_paper = 0
    total_ribbon = 0
    for dims in dimensions:

        length, width, height = parse_and_format_dimensions(dims)
        area = calculate_surface_area(length, width, height)
        slack = calculate_slack(length, width, height)
        present_area = area + slack
        total_paper += present_area
        ribbon_length = calculate_ribbon(length, width, height)
        total_ribbon += ribbon_length

    # get result
    print(total_paper)
    print(total_ribbon)
